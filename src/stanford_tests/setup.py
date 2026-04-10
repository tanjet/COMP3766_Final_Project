from setuptools import find_packages, setup

package_name = 'stanford_tests'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ubuntu',
    maintainer_email='tanjett@mun.ca',
    description='Test nodes for Stanford robot',
    license='MIT',
    entry_points={
        'console_scripts': [
            'fk_test = stanford_tests.fk_test:main',
            'ik_test = stanford_tests.ik_test:main',
        ],
    },
)