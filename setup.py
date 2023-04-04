from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = f.read().strip().split("\n")

# get version from __version__ variable in madayin/__init__.py
from madayin import __version__ as version

setup(
	name="madayin",
	version=version,
	description="Madayin customization",
	author="Bhavesh",
	author_email="info@nesscale.com",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
