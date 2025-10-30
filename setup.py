from setuptools import setup, find_packages

setup(
    name='mypackage',                     # Your package name
    version='1.0.0',                      # Version of your package
    author='Aritra Pain',
    author_email='aritra042003@gmail.com',
    description='A simple example package using setuptools',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/aritra042003/mypackage',  # Replace with your real repo URL
    packages=find_packages(),             # Automatically finds all sub-packages
    install_requires=[
        'requests>=2.30.0',
    ],
    entry_points={
        'console_scripts': [
            'runapp = mypackage.main:main',  # Command to run your app
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.8',
)
