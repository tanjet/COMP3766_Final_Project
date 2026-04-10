from setuptools import find_packages, setup

package_name = 'stanford_trajectory'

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
    description='Trajectory generation for Stanford robot',
    license='MIT',
    entry_points={
        'console_scripts': [
            'traj_node = stanford_trajectory.traj_node:main',
        ],
    },
)