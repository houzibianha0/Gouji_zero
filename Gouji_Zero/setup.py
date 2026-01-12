from setuptools import setup, find_packages

setup(
    name='gouji',
    version='0.1.0',
    description='Gouji Zero Environment',
    packages=find_packages(),
    install_requires=[
        'numpy>=1.19.0',
        'torch>=1.8.0',
        'rlcard',
    ],
    python_requires='>=3.6',
)
