#!/usr/bin/env python3
"""
BMW M3 Data Acquisition System - Setup Script
"""

from setuptools import setup, find_packages
import os

# Read the contents of README file
this_directory = os.path.abspath(os.path.dirname(__file__))
with open(os.path.join(this_directory, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

# Read requirements
with open(os.path.join(this_directory, 'requirements.txt'), encoding='utf-8') as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name='bmw-m3-daq',
    version='1.0.0',
    author='Zeke',
    description='Complete data acquisition system for BMW M3 E46 track day monitoring',
    long_description=long_description,
    long_description_content_type='text/markdown',
    url='<your-repo-url>',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'Intended Audience :: Science/Research',
        'Topic :: Scientific/Engineering',
        'Topic :: System :: Hardware',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Operating System :: POSIX :: Linux',
        'Environment :: Web Environment',
    ],
    python_requires='>=3.9',
    install_requires=requirements,
    extras_require={
        'dev': [
            'pytest>=7.4.0',
            'pytest-cov>=4.1.0',
            'pytest-mock>=3.11.1',
            'black>=23.7.0',
            'flake8>=6.1.0',
            'isort>=5.12.0',
        ],
        'hardware': [
            'RPi.GPIO>=0.7.1',
            'smbus2>=0.4.2',
            'w1thermsensor>=2.0.0',
        ],
    },
    entry_points={
        'console_scripts': [
            'bmw-daq=main:main',
            'bmw-daq-dashboard=dashboard.app:main',
            'bmw-daq-analyze=analysis.session:main',
        ],
    },
    package_data={
        'dashboard': [
            'templates/*.html',
            'static/css/*.css',
            'static/js/*.js',
        ],
    },
    include_package_data=True,
    zip_safe=False,
    keywords='bmw m3 data-acquisition obd2 gps accelerometer raspberry-pi track-day motorsports',
    project_urls={
        'Bug Reports': '<your-repo-url>/issues',
        'Source': '<your-repo-url>',
        'Documentation': '<your-repo-url>/blob/main/README.md',
    },
)
