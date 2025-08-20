import os
import pathlib
import setuptools
from setuptools import setup, Extension
from setuptools.command.build_ext import build_ext
import pybind11, numpy

HERE = pathlib.Path(__file__).parent
CONDA_PREFIX = os.environ["CONDA_PREFIX"]
EIGEN_INCLUDE = os.path.join(CONDA_PREFIX, "Library", "include", "eigen3")

ext_modules = [
    Extension(
        "coperception.utils.mapping.mapping",
        [str(HERE / "coperception/utils/mapping/dynamic_library/mapping.cpp")],
        include_dirs=[pybind11.get_include(), numpy.get_include(), EIGEN_INCLUDE],
        language="c++",
    )
]

# The text of the README file
README = (HERE / "README.md").read_text()

setup(
    name="coperception",
    version="0.0.11",
    package_data={
        "": ["*.so", "*.pyd"],
    },
    packages=setuptools.find_packages(),
    license="apache-2.0",
    description="A library for collaborative perception.",
    long_description_content_type="text/markdown",
    author="AI4CE Lab @NYU",
    author_email="dm4524@nyu.edu",
    url="https://ai4ce.github.io/",
    download_url="https://github.com/coperception/coperception/archive/refs/tags/v0.0.1-alpha.tar.gz",
    keywords=[
        "computer-vision",
        "deep-learning",
        "autonomous-driving",
        "collaborative-learning",
        "knowledge-distillation",
        "communication-networks",
        "multi-agent-learning",
        "multi-agent-system",
        "3d-object-detection",
        "graph-learning",
        "point-cloud-processing",
        "v2x-communication",
        "multi-agent-perception",
        "3d-scene-understanding",
    ],
    install_requires=[
        "numpy",
        "torch",
        "opencv-python",
        "torchvision",
        "typing",
        "nuscenes-devkit",
        "pyquaternion",
        "numba",
        "matplotlib",
        "mmcv",
        "terminaltables",
        "shapely",
        "seaborn",
        "pybind11",
    ],
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python :: 3.10",
    ],
)
