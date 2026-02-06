# -*- coding: utf-8 -*-
import os, sys, shutil, subprocess

def run_cmd(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean_build_dir(path):
    """build 디렉터리 내부만 삭제하되, *.rxt 파일은 보존"""
    if os.path.isdir(path):
        print(f"🧹 빌드 디렉토리 클린업(보존: *.rxt): {path}")
        for item in os.listdir(path):
            if item.endswith(".rxt"):
                continue
            p = os.path.join(path, item)
            if os.path.isdir(p):
                shutil.rmtree(p, ignore_errors=True)
            else:
                os.remove(p)
    else:
        os.makedirs(path, exist_ok=True)

def clean_install_dir(path):
    """install 디렉터리는 전부 삭제"""
    if os.path.isdir(path):
        print(f"🧹 설치 디렉터리 제거: {path}")
        shutil.rmtree(path, ignore_errors=True)

def copy_license(src_dir, install_root):
    """LICENSE, COPYING, COPYRIGHT 중 하나를 설치 경로에 복사"""
    for fname in ("LICENSE", "COPYING", "COPYRIGHT"):
        src = os.path.join(src_dir, fname)
        if os.path.isfile(src):
            dst = os.path.join(install_root, "LICENSE")
            print(f"📄 Copying {fname} → {dst}")
            shutil.copy(src, dst)
            break

def write_build_marker(build_root):
    marker = os.path.join(build_root, "build.rxt")
    print(f"📝 Touching build marker: {marker}")
    open(marker, "a").close()

def build(source_path, build_path, install_path, targets):
    version = os.environ["REZ_BUILD_PROJECT_VERSION"]
    src_dir = os.path.join(source_path, "source", f"ninja-{version}")

    # 1) build dir 클린업(.rxt 보존)
    clean_build_dir(build_path)

    # 2) install 타겟이면 전체 클린업
    if "install" in targets:
        install_root = f"/core/Linux/APPZ/packages/ninja/{version}"
        clean_install_dir(install_root)
    else:
        install_root = install_path

    # 3) 소스 디렉토리 확인
    if not os.path.isdir(src_dir):
        raise FileNotFoundError(f"소스 디렉토리가 없습니다: {src_dir}")
    print(f"✅ Source directory: {src_dir}")

    # 4) Ninja 부트스트랩 빌드
    #    → system Python3 을 명시 호출해서 pipes 모듈 문제를 회피
    run_cmd("/usr/bin/python3 configure.py --bootstrap", cwd=src_dir)

    # 5) install 단계 처리
    if "install" in targets:
        bin_dir = os.path.join(install_root, "bin")
        os.makedirs(bin_dir, exist_ok=True)
        # 바이너리 복사
        src_bin = os.path.join(src_dir, "ninja")
        dst_bin = os.path.join(bin_dir, "ninja")
        print(f"📦 Installing ninja → {dst_bin}")
        shutil.copy(src_bin, dst_bin)
        run_cmd(f"chmod +x {dst_bin}")
        # 라이선스 복사
        copy_license(src_dir, install_root)
        # package.py 복사
        pkg_py_dst = os.path.join(install_root, "package.py")
        print(f"📄 Copying package.py → {pkg_py_dst}")
        shutil.copy(os.path.join(source_path, "package.py"), pkg_py_dst)
        # build.rxt 마커 생성
        write_build_marker(build_path)

    print(f"✅ ninja-{version} 빌드/설치 완료: {install_root}")

if __name__ == "__main__":
    build(
        source_path   = os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path    = os.environ["REZ_BUILD_PATH"],
        install_path  = os.environ["REZ_BUILD_INSTALL_PATH"],
        targets       = sys.argv[1:]
    )

