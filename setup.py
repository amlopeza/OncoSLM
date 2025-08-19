import setuptools 

with open("README.md", "r") as fh:
    long_description = fh.read()

def read_requirements():
    with open('requirements.txt') as f:
        return [line.strip() for line in f.readlines() if line.strip() and not line.startswith('#') and '@' not in line]

setuptools.setup(
    name="OncoSLM",
    version="0.0.1",
    author="Ana Maria Lopez",
    author_email="",
    description="",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=setuptools.find_packages(),
    include_package_data=True,
    install_requires=read_requirements(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: Restricted",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    entry_points=''' '''
)