"""Functions used in preparing Guido's gorgeous lasagna.

Learn about Guido, the creator of the Python language:
https://en.wikipedia.org/wiki/Guido_van_Rossum

This is a module docstring, used to describe the functionality
of a module and its functions and/or classes.
"""


#TODO: define your EXPECTED_BAKE_TIME (required) and PREPARATION_TIME (optional) constants below.
EXPECTED_BAKE_TIME = 40;
PREPARATION_TIME = 2;

#TODO: Remove 'pass' and complete the 'bake_time_remaining()' function below.
def bake_time_remaining(elapsed_bake_time: int) -> int: 
    """Calculate the bake time remaining.

    :param elapsed_bake_time: int - baking time already elapsed.
    :return: int - remaining bake time (in minutes) derived from 'EXPECTED_BAKE_TIME'.

    Function that takes the actual minutes the lasagna has been in the oven as
    an argument and returns how many minutes the lasagna still needs to bake
    based on the `EXPECTED_BAKE_TIME`.
    """
    return EXPECTED_BAKE_TIME - elapsed_bake_time


#TODO: Define the 'preparation_time_in_minutes()' function below.
# To avoid the use of magic numbers (see: https://en.wikipedia.org/wiki/Magic_number_(programming)), you should define a PREPARATION_TIME constant.
# You can do that on the line below the 'EXPECTED_BAKE_TIME' constant.
# This will make it easier to do calculations, and make changes to your code.
def preparation_time_in_minutes(number_of_layers):
    """Calculate the bake time needed
    
    :param number_of_layers: int - the number of layers in the lasagna.
    :return int - total amount of time required to do that.
    
    Function that takes number of layers on the lasagna as the actual argument
   and returns how many minutes the lasagna needs to get that much amount of layers on it
   based on the `PREPARATION_TIME`.
   """
    return number_of_layers * PREPARATION_TIME
#TODO: define the 'elapsed_time_in_minutes()' function below.
def elapsed_time_in_minutes(number_of_layers: int, elapsed_bake_time: int) -> int:
    """Calcuate the total minutes required for cooking
    
    :param number_of_layers: int - The number of layers added to lasagna.
    :param elapsed_bake_time: int - The number of minutes the lasagna has spent baking in the oven already.
    :return int - Total amount you haven been in the kitchen cooking.
    
    Function that takes number_of_layers and elapsed_bake_time as an actual argument and returns how much total minutes we have spend been in the kitchen cooking based on Your preparation time + The total the lasagna has spent baking in the oven.
    """
    total_preparation_time = preparation_time_in_minutes(number_of_layers)
    return total_preparation_time + elapsed_bake_time

# TODO: Remember to go back and add docstrings to all your functions
#  (you can copy and then alter the one from bake_time_remaining.)
