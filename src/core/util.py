from shared import *

from pathlib import Path


def getMapName(path: str) -> str:
    path = Path(path).as_posix()
    if "maps/" in path:
        path = path.split("maps/")[1]
    path = path.replace(".bsp", "")
    return path
def getMapBasename(map: str) -> str:
    map_list = map.split("/")
    map = map_list[len(map_list)-1]
    return map
def getMapSubdir(map: str) -> str:
    subdir = map.split(getMapBasename(map))[0]
    return subdir