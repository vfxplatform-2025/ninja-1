# -*- coding: utf-8 -*-
import os

name        = "ninja"
version     = os.environ.get("REZ_BUILD_PROJECT_VERSION", "1.11.1")
authors     = ["Ninja Maintainers"]
description = "Ninja는 고성능 빌드 시스템입니다."


# install 단계 실행
build_command = "python {root}/rezbuild.py install"

def commands():
    # 빌드/실행 시 ninja 바이너리가 PATH에 올라오도록
    env.PATH.prepend("{root}/bin")

