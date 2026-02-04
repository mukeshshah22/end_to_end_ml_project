from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT="-e ."
def get_requirements(file_path:str)->List[str]:
    with open(file_path) as f: #“Open the file, call it f, use it, and automatically close it when done.”
        requirements=f.readlines()
        requirements=[req.replace("\n","") for req in requirements]
        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)
    return requirements

setup(
    name="ml project" ,
    version="0.01" ,
    author="mukesh shah" ,
    author_email="mukeshshah98144@gmail.com",
    packages=find_packages() ,
    install_requires=get_requirements("requirements.txt")

)

