from moveit_configs_utils import MoveItConfigsBuilder
from moveit_configs_utils.launches import generate_demo_launch


def generate_launch_description():
    moveit_config = MoveItConfigsBuilder(
        "stanford_robot",
        package_name="stanford_config"
    ).to_moveit_configs()

    return generate_demo_launch(
        moveit_config,
        launch_arguments={
            "use_fake_hardware": "true",
            "use_sim_time": "true"
        }.items()
    )