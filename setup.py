# setup.py
from setuptools import setup
from Cython.Build import cythonize

setup(
    name='DAPS_Feature_Extractor',
    ext_modules=cythonize("DAPS_feature_extraction.pyx"),
    zip_safe=False,
)