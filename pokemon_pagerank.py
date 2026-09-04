"""Main code for calculating the type rankings."""

import type_values


class TypeCombination:
    """Class representing a grouping of up to three types - one or two
    defensive types and one attacking type.
    
    Attributes:
        type_1: An int representing the first defensive type.
        type_2: An int representing the second defensive type.
        type_attack: An int representing the attacking type.
        chart: A list of floats for type multipliers.
        is_stab: A bool representing a match between attacking and defending typing.
        rank: A float representing the current score of this combination.
        win_list: A list of ints representing the indices of combinations this one beats.
        lose_list: A list of ints representing the indices of combinations this one loses to."""

    def __init__(self, t_1: int, t_2: int, attack: int, chart: list[float]):
        """Create a combination based on the given types and interactions.

        Args:
            t_1: An int representing the first defensive type.
            t_2: An int representing the second defensive type.
            attack: An int representing the attacking type.
            chart: A list of floats for type interaction multipliers."""

        self.type_1 = t_1
        self.type_2 = t_2
        self.type_attack = attack
        self.chart = chart

        # If the attacking type matches a defensive type, damage
        # calculation is impacted.
        self.is_stab = t_1 == attack or t_2 == attack

        # Variables used by the ranking algorithm.
        self.rank = 0.0
        self.win_list = []
        self.lose_list = []

    def __str__(self):
        type_1_string = type_values.TYPE_LIST[self.type_1]
        # Pokemon can't double up on the same type, so use a dash to
        # in the second type slot to represent a mono-type combination.
        if self.type_1 == self.type_2:
            type_2_string = "-"
        else:
            type_2_string = type_values.TYPE_LIST[self.type_2]
        attack_string = type_values.TYPE_LIST[self.type_attack]

        return f"{type_1_string.capitalize()}/{type_2_string.capitalize()}:{attack_string.capitalize()} ({self.rank})"


def build_combinations() -> list[TypeCombination]:
    """Create a list containing all possible pairings of types and return it.

    Returns:
        A list of TypeCombination objects representing all possible
        combinations of types."""

    combination_list = []

    for i in range(18):
        for j in range(i, 18):
            for k in range(18):
                type_damage_values = []
                for x in range(18):
                    # The defensive properties of both types are
                    # combined, but combinations of only one type keep
                    # the base value, not the value squared.
                    if i != j:
                        type_damage_values.append(
                            type_values.TYPE_CHART[x][i] * type_values.TYPE_CHART[x][j]
                        )
                    else:
                        type_damage_values.append(type_values.TYPE_CHART[x][i])

                new_combination = TypeCombination(i, j, k, type_damage_values)
                combination_list.append(new_combination)

    return combination_list


def determine_winner(
    combination_1: TypeCombination, combination_2: TypeCombination
) -> int:
    """Given two combinations, calculate which has the higher damage
    multiplier into the other.

    Args:
        combination_1: A TypeCombination object representing the first combo to compare.
        combination_2: A TypeCombination object representing the second combo to compare.

    Returns:
        An int for the final comparison; 1 if combination_1 is stronger, -1 for combination_2,
        and 0 for a tie."""

    combination_1_damage_out = combination_2.chart[combination_1.type_attack]
    if combination_1.is_stab:
        combination_1_damage_out *= type_values.STAB_VALUE

    combination_2_damage_out = combination_1.chart[combination_2.type_attack]
    if combination_2.is_stab:
        combination_2_damage_out *= type_values.STAB_VALUE

    if combination_1_damage_out > combination_2_damage_out:
        return 1
    elif combination_1_damage_out < combination_2_damage_out:
        return -1
    else:
        return 0


def run_matchups(combination_list: list[TypeCombination]):
    """Run the determine_winner comparison on every pair of combinations,
    and record the results in the objects.

    Args:
        combination_list: A list of TypeCombination objects to compare."""

    combination_count = len(combination_list)

    for combination_1_index in range(combination_count):
        for combination_2_index in range(combination_1_index + 1, combination_count):
            result = determine_winner(
                combination_list[combination_1_index],
                combination_list[combination_2_index],
            )

            match result:
                case 1:
                    combination_list[combination_1_index].win_list.append(
                        combination_2_index
                    )
                    combination_list[combination_2_index].lose_list.append(
                        combination_1_index
                    )
                case -1:
                    combination_list[combination_2_index].win_list.append(
                        combination_1_index
                    )
                    combination_list[combination_1_index].lose_list.append(
                        combination_2_index
                    )
                # This represents the case of a tie, where
                # determine_winner returns 0.
                case _:
                    pass


# These values are used to stop the algorithm from running infinitely,
# either after reaching an acceptable result accuracy or number of runs.
MARGIN_OF_ERROR = 0
MAX_ITERATIONS = 100


def apply_pagerank(combination_list: list[TypeCombination], iterations=0):
    """Assign a ranking to the given combinations using their wins and
    losses, including a weighting for the importance of a win/loss.

    Args:
        combination_list: A list of TypeCombination objects to rank.
        iterations: The number of times the algorithm has already been run."""

    # Give each combination a default value based on the number of
    # combinations created on first run of the algorithm.
    if iterations == 0:
        for combination in combination_list:
            combination.rank = 1.0 / len(combination_list)

    # Start of a new run of the algorithm.
    iterations += 1
    new_ranks = []

    # For each win a combination has, get the losing combination's rank
    # divded by its number of losses to create a measure of "strength",
    # and store the sum of all such values for this combination.
    for combination_1 in combination_list:
        new_rank = 0
        for combination_2_win_index in range(len(combination_1.win_list)):
            combination_2_index = combination_1.win_list[combination_2_win_index]
            combination_2 = combination_list[combination_2_index]
            new_rank += combination_2.rank / len(combination_2.lose_list)

        new_ranks.append(new_rank)

    # Calculate how different the new results are from the previous
    # results, and then assign the new values to the combinations.
    # If the highest margin is zero, that means the values have
    # stabilized and won't change if run again!
    highest_margin = 0
    for combination_index in range(len(combination_list)):
        margin = abs(
            combination_list[combination_index].rank / new_ranks[combination_index] - 1
        )
        if margin > highest_margin:
            highest_margin = margin

        combination_list[combination_index].rank = new_ranks[combination_index]

    # TODO: Graphically display the rankings for users to follow as it changes.

    # Apply the algorithm again if the ranking hasn't stabilized yet and
    # the run count hasn't maxed out yet.
    if highest_margin > MARGIN_OF_ERROR and iterations < MAX_ITERATIONS:
        apply_pagerank(combination_list, iterations)


def finalize_rankings(combination_list: list[TypeCombination]):
    """Take the combinations and organize them by their final ranking.

    Args:
        combination_list: A list of TypeCombination objects to sort."""

    combination_list.sort(key=lambda combination: -combination.rank)

    # Normalize the rankings based on the highest ranked combination,
    # otherwise the written score has no reference for strength for users.
    for index in range(len(combination_list) - 1):
        combination_list[index + 1].rank /= combination_list[0].rank

    combination_list[0].rank = 1


def write_results(combination_list: list[TypeCombination]):
    """Output the final ranking to a text file.

    Args:
        combination_list: A sorted list of TypeCombination objects to record."""

    with open("results.txt", "w") as results_file:
        for combo in combination_list:
            results_file.write(str(combo) + "\n")


def main():
    """Run the calculations and record the results."""

    print("Building type combinations...")
    combo_list = build_combinations()
    print("Running matchups...")
    run_matchups(combo_list)
    print("Applying PageRank algorithm...")
    apply_pagerank(combo_list)
    print("Finalizing rankings...")
    finalize_rankings(combo_list)
    print("Writing results to file...")
    write_results(combo_list)
    print("Ranking complete.")


if __name__ == "__main__":
    main()
