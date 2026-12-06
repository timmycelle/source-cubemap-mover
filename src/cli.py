from shared import *
from core import cubemap, util

import argparse
import os
import json
from pathlib import Path


parser.add_argument("--verbose", "-v", action="store_true")
singular = parser.add_argument_group("Singular")
singular.add_argument("--input-map-format", type=str, default=r"%subdir%map")
singular.add_argument("--input-map", type=str)
singular.add_argument("--output-map-format", type=str, default=r"%subdir%map")
singular.add_argument("--output-map", type=str)
multiple = parser.add_argument_group("Multiple")
multiple.add_argument("--input-maps-list", type=str)
multiple.add_argument("--input-maps-format", type=str, default=r"%subdir%map")
multiple.add_argument("--input-maps-dir", type=str)
multiple.add_argument("--output-maps-format", type=str, default=r"%subdir%map")
multiple.add_argument("--output-maps-dir", type=str)
args = parser.parse_args()

maps: list[dict] = []

def getMapPayload(p_input: str, p_output: str, input_format: str, output_format: str):
    p_input = Path(p_input).as_posix()
    p_output = Path(p_output).as_posix()
    input = util.getMapName(p_input)
    input_basename = util.getMapBasename(input)
    input_subdir = util.getMapSubdir(input)
    input = input_format
    input = input.replace(r"%map", input_basename)
    input = input.replace(r"%subdir", input_subdir)
    output = util.getMapName(p_output)
    output_basename = util.getMapBasename(output)
    output_subdir = util.getMapSubdir(output)
    output = output_format
    output = output.replace(r"%map", output_basename)
    output = output.replace(r"%subdir", output_subdir)
    map = {
        "p_bsp_in": p_input,
        "p_bsp_out": p_output,
        "bsp_in": input,
        "bsp_out": output
    }
    return map

if args.input_maps_dir and args.output_maps_dir and args.input_maps_list:
    maplist = open(args.input_maps_list, "r").read().split("\n")
    for map in maplist: maps.append(
        getMapPayload(
            os.path.join(args.input_maps_dir, map+".bsp"),
            os.path.join(args.output_maps_dir, map+".bsp"),
            args.input_maps_format,
            args.output_maps_format
        )
    )
elif args.input_map and args.output_map:
    maps.append(getMapPayload(
        args.input_map,
        args.output_map,
        args.input_map_format,
        args.output_map_format
    ))

print("=== Maps ===")
for map in maps:
    print(json.dumps(map, indent=4))
    cubemap.convert(
        map["p_bsp_in"],
        map["p_bsp_out"],
        map["bsp_in"],
        map["bsp_out"],
        args.verbose
    )