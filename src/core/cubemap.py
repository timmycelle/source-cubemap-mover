from shared import *
from core import util

from srctools.bsp import BSP
import shutil
import io
import zipfile


def convert(p_bsp_in: str, p_bsp_out: str, bsp_in: str | None = None, bsp_out: str | None = None, verbose: bool = False):
    if bsp_in is None: bsp_in = util.getMapName(p_bsp_in)
    if bsp_out is None: bsp_out = util.getMapName(p_bsp_out)
    if bsp_in == bsp_out: exit()
    p_work_dir = Path(os.path.join(p_temp_dir, Path(bsp_in).stem)).as_posix()

    print(f"Moving map materials from '{bsp_in}' to '{bsp_out}'\n")

    if not os.path.exists(p_temp_dir): os.mkdir(p_temp_dir)
    if not os.path.exists(p_work_dir): os.mkdir(p_work_dir)

    if verbose: print("=== Materials:")
    bsp_input = BSP(p_bsp_in)

    for filename in bsp_input.pakfile.namelist():
        p_filename = os.path.join(p_work_dir, filename)
        bsp_input.pakfile.extract(filename, p_work_dir)
        if filename.startswith(f"materials/maps/{bsp_in}/"):
            if filename.endswith(".vmt"):
                filename_data = open(p_filename, "r", encoding="utf-8").read().replace(bsp_in, bsp_out)
                open(p_filename, "w", encoding="utf-8").write(filename_data)

    src = Path(os.path.join(p_work_dir, "materials", "maps", bsp_in))
    dest = Path(os.path.join(p_work_dir, "materials", "maps", bsp_out))
    dest.mkdir(parents=True, exist_ok=True)
    for file in src.rglob("*"):
        if file.is_file():
            if file.suffix.lower() != ".vmt":
                shutil.move(str(file), str(dest / file.name))

    if os.path.exists(p_bsp_out): Path(p_bsp_out).unlink(missing_ok=True)
    shutil.copyfile(p_bsp_in, p_bsp_out)
    if os.path.exists(p_bsp_out):
        bsp_output = BSP(p_bsp_out)
        bsp_pak_buffer = io.BytesIO()
        with zipfile.ZipFile(bsp_pak_buffer, "w", zipfile.ZIP_STORED) as zip:
            for root, dirs, files in os.walk(p_work_dir):
                for file in files:
                    full_path = os.path.join(root, file)
                    zip_internal_path = Path(os.path.relpath(full_path, p_work_dir)).as_posix()
                    zip.write(full_path, zip_internal_path)
                    if verbose: print(zip_internal_path)
        bsp_pak_buffer.seek(0)
        bsp_output.pakfile = zipfile.ZipFile(bsp_pak_buffer)
        bsp_output.save()

    shutil.rmtree(p_work_dir)