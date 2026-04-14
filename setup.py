"""
Setup script for AI Autonomous Navigation System
"""

from setuptools import setup, find_packages

setup(
    name="ai-autonomous-navigation",
    version="1.0.0",
    author="Your Name",
    description="AI-Based Autonomous Navigation System using A* Path Planning",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.24.3",
        "pandas>=2.0.3",
        "matplotlib>=3.7.2",
        "opencv-python>=4.8.0",
        "pygame>=2.5.2",
        "scipy>=1.11.1",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
    ],
)