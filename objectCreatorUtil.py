import maya.cmds as cmds

def CreateObject(obj):
	if obj == 'cone':
		cmds.polyCone()
	elif obj == 'cube':
		cmds.polyCube()
	elif obj == 'sphere':
		cmds.polySphere()
	elif obj == 'torus':
		cmds.polyTorus()
	else:
		cmds.warning(f'Unkown :{obj}')

def RenameObject(name):
	selection = cmds.ls(selection=True)

	if not selection:
		cmds.warning('No Object Selected')
		return

	new_name = f'{name}'
	print(f'Rename{selection[0]} to {new_name}')

	cmds.rename(selection[0], new_name)