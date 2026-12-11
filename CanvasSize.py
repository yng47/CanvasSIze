import c4d
from c4d import gui

ID_W = 1001
ID_H = 1002


class ExtendCameraDialog(gui.GeDialog):

    def CreateLayout(self):
        self.SetTitle("Extend Camera")

        self.GroupBegin(2000, c4d.BFH_SCALEFIT, 2, 0)
        self.GroupBorderSpace(10, 10, 10, 10)

        self.AddStaticText(2001, c4d.BFH_LEFT, name="Width:")
        self.AddEditNumberArrows(ID_W, c4d.BFH_SCALEFIT, 120)

        self.AddStaticText(2002, c4d.BFH_LEFT, name="Height:")
        self.AddEditNumberArrows(ID_H, c4d.BFH_SCALEFIT, 120)

        self.GroupEnd()

        self.AddDlgGroup(c4d.DLG_OK | c4d.DLG_CANCEL)

        return True

    def InitValues(self):
        rd = doc.GetActiveRenderData()
        self.SetInt32(ID_W, int(rd[c4d.RDATA_XRES]))
        self.SetInt32(ID_H, int(rd[c4d.RDATA_YRES]))
        return True

    def Command(self, wid, msg):

        if wid == c4d.DLG_CANCEL:
            self.Close()
            return True

        if wid != c4d.DLG_OK:
            return True

        new_w = self.GetInt32(ID_W)
        new_h = self.GetInt32(ID_H)

        if new_w <= 0 or new_h <= 0:
            gui.MessageDialog("Invalid resolution.")
            return True

        cam = doc.GetActiveObject()
        rd = doc.GetActiveRenderData()

        if not cam:
            gui.MessageDialog("Select a Redshift camera.")
            return True

        old_w = rd[c4d.RDATA_XRES]
        old_h = rd[c4d.RDATA_YRES]

        k = (new_w / new_h) / (old_w / old_h)
        name = f"{new_w}x{new_h}"

        try:
            sensor = cam[c4d.RSCAMERAOBJECT_SENSOR_SIZE]
            shift = cam[c4d.RSCAMERAOBJECT_SENSOR_SHIFT]
        except Exception:
            gui.MessageDialog("Select a valid Redshift camera.")
            return True

        # Preserve original global transformation
        original_matrix = cam.GetMg()

        # Duplicate camera and render settings
        new_cam = cam.GetClone()
        new_rd = rd.GetClone()

        if new_cam is None or new_rd is None:
            gui.MessageDialog("Could not duplicate camera or settings.")
            return True

        new_cam.SetName(name)
        new_rd.SetName(name)

        # Remove protection and calibration tags
        blocked_tags = (
            c4d.Tprotection,
            c4d.Tcameracalibrator
        )

        for tag in new_cam.GetTags():
            if tag.GetType() in blocked_tags:
                tag.Remove()

        # Compensate camera projection
        new_cam[c4d.RSCAMERAOBJECT_SENSOR_SIZE] = c4d.Vector(
            sensor.x * k,
            sensor.y,
            sensor.z
        )

        new_cam[c4d.RSCAMERAOBJECT_SENSOR_SHIFT] = c4d.Vector(
            shift.x / k,
            shift.y,
            shift.z
        )

        # Synchronize resolution and film aspect
        new_rd.SetResolution(new_w, new_h, 1.0)

        doc.StartUndo()

        try:
            # Insert new camera
            new_cam.InsertAfter(cam)
            doc.AddUndo(c4d.UNDOTYPE_NEWOBJ, new_cam)

            # Restore original transformation
            new_cam.SetMg(original_matrix)

            # Insert new render settings
            doc.InsertRenderData(new_rd, pred=rd)
            doc.AddUndo(c4d.UNDOTYPE_NEWOBJ, new_rd)

            # Activate new render settings
            doc.SetActiveRenderData(new_rd)

            # Activate new camera
            doc.SetActiveObject(new_cam)
            doc.GetActiveBaseDraw().SetSceneCamera(new_cam)

        finally:
            doc.EndUndo()

        c4d.EventAdd()

        self.Close()
        return True


def main():
    dlg = ExtendCameraDialog()
    dlg.Open(
        c4d.DLG_TYPE_MODAL,
        defaultw=300,
        defaulth=140
    )


if __name__ == "__main__":
    main()