## Canvas Size for Cinema 4D

A simple tool that brings the familiar **Canvas Size** functionality from 2D applications into Cinema 4D.

Change the output dimensions without altering the camera perspective or distorting the scene composition.

- Simple dialog with width and height inputs.
- Automatically compensates camera sensor size and projection shift.
- Creates and activates a new camera and render settings, named after the chosen resolution.
- Removes protection and calibration tags from the new camera.
- Keeps the original camera and render settings untouched.

Tested with Redshift cameras in Cinema 4D 2027.

Installation guide:  
• Place both CanvasSize.tif and CanvasSize.py into your  
`C:\Users\***USERNAME***\AppData\Roaming\Maxon\***MAXONVERSION***\library\scripts`  
• Change Username and Maxon Version in path to match your build.  
• Inside Cinema4D find scipt in Extensions -> User Scripts.  
• Alternatively make button for your toolbar via Window -> Customization -> Command Manager, toggle "Edit Palettes", in Name Filter type "CanvasSize", drag into desired location in your editor. Window -> Customization -> Save Layout (choose prefered layout or simply "save as startup").
