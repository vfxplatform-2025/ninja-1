#!/usr/bin/env bash
set -e

# 1) 버전 결정 (Rez env 우선, 없으면 디렉토리명에서 추출)
if [ -n "$REZ_BUILD_PROJECT_VERSION" ]; then
    version="$REZ_BUILD_PROJECT_VERSION"
else
    dirname=$(basename "$(pwd)")
    version="${dirname#ninja-}"
    echo "⚠️ REZ_BUILD_PROJECT_VERSION이 없어서 dirname에서 버전 추출: $version"
fi

# 2) 아카이브 정보
archive="v${version}.tar.gz"
url="https://github.com/ninja-build/ninja/archive/refs/tags/v${version}.tar.gz"

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source_dir="${script_dir}/source"
mkdir -p "${source_dir}"

# 3) 다운로드 & 유효성 검사
if [ ! -f "${source_dir}/${archive}" ] || ! gzip -t "${source_dir}/${archive}" &> /dev/null; then
    echo "⏳ Ninja ${version} 소스 다운로드 중..."
    rm -f "${source_dir}/${archive}"
    curl -L -o "${source_dir}/${archive}" "${url}"
else
    echo "✅ ${archive} 이미 존재하고 유효합니다."
fi

# 4) 기존 소스 제거 및 추출
rm -rf "${source_dir}/ninja-${version}"
echo "📂 아카이브 추출: ${archive} → ${source_dir}"
tar -xzf "${source_dir}/${archive}" -C "${source_dir}"

# GitHub 자동 tarball은 디렉토리명이 ninja-${version}이 아닐 수 있어서 보정
extracted=$(tar -tf "${source_dir}/${archive}" | head -1 | cut -f1 -d"/")
if [ "${extracted}" != "ninja-${version}" ]; then
    mv "${source_dir}/${extracted}" "${source_dir}/ninja-${version}"
fi

echo "✅ Ninja ${version} 소스 준비 완료: ${source_dir}/ninja-${version}"

