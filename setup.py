from setuptools import setup, find_packages

setup(
    name='pybox-cli',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[],
    entry_points={
        'console_scripts': [
            'pybox=pybox.cli:main',
        ],
    },
    author='Satyam Rana',
    description='A zero-activation Python environment manager, inspired by Node.js style.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/satyamranatc/pybox',
    license='MIT',  # ✅ Correct field
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.7',
)
