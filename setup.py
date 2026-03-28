from setuptools import setup, find_packages

setup(
    name='scalable-inference-orchestrator',
    version='1.0.0',
    packages=find_packages(include=['core', 'core.*']),
    install_requires=open("requirements.txt").read().splitlines(),
)