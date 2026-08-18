from setuptools import setup, find_packages

setup(
    name="favrecon",
    version="1.0.0",
    author="Ishita Chhabra",
    author_email="blogwithishita@gmail.com",
    description="Favicon Hash Reconnaissance Tool - Identify technologies and generate search engine queries from favicon hashes",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/cyber-ishita/favrecon",
    packages=find_packages(),
    install_requires=[
        "httpx>=0.27.0",
        "mmh3>=4.0.0",
    ],
    entry_points={
        "console_scripts": [
            "favrecon=favrecon.cli:main",
        ],
    },
    python_requires=">=3.9",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Security",
    ],
)
