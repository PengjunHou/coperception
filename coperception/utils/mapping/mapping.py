import platform
import pkg_resources
import importlib.util
import sys

def __bootstrap__():
    global __bootstrap__, __loader__, __file__

    py_version = f"{sys.version_info.major}{sys.version_info.minor}"
    supported_systems = {
        'Windows': f'mapping.cp{py_version}-win_amd64.pyd',
        'Linux': f'mapping.cpython-{sys.version_info.major}{sys.version_info.minor}m-x86_64-linux-gnu.so'
    }

    current_system = platform.system()
    if current_system not in supported_systems:
        raise NotImplementedError(
            f'Your system: {current_system}, Python {py_version}, not supported. '
            'Please build the mapping shared library manually.'
        )

    plugin_name = supported_systems[current_system]
    __file__ = pkg_resources.resource_filename(__name__, plugin_name)
    __loader__ = None
    del __bootstrap__, __loader__

    spec = importlib.util.spec_from_file_location(__name__, __file__)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

__bootstrap__()
