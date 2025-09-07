import os
import pickle
import sys
import copyreg

# map Python2 -> Python3 modules
sys.modules['copy_reg'] = copyreg
sys.modules['copy_reg\r'] = copyreg

class CleanUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        # remove stray \r
        module = module.replace("\r", "")
        name = name.replace("\r", "")

        # remap old sklearn module paths
        if module == "sklearn.svm.classes":
            module = "sklearn.svm._classes"

        return super().find_class(module, name)

INPUT_DIR = "output"

pairs = [
    ("recognizer.pickle", "recognizer_clean.pickle"),
    ("le.pickle", "le_clean.pickle")
]

for src_name, dst_name in pairs:
    src = os.path.join(INPUT_DIR, src_name)
    dst = os.path.join(INPUT_DIR, dst_name)

    if not os.path.exists(src):
        print(f"[SKIP] {src} not found.")
        continue

    print(f"[LOAD] {src} ...")
    with open(src, "rb") as f:
        obj = CleanUnpickler(f).load()

    print(f"[SAVE] {dst} ...")
    with open(dst, "wb") as f:
        pickle.dump(obj, f, protocol=4)

    print(f"[OK] Created {dst}")

print("✅ Done. Check the output/ directory for *_clean.pickle files.")
