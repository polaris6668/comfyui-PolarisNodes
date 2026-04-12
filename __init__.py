from .save_to_path_node import SaveFileToPath

NODE_CLASS_MAPPINGS = {
    "SaveFileToPath": SaveFileToPath,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "SaveFileToPath": "Save File to Path",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']