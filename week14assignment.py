
def build_voter_map(registry_list):
    voter_map = {}
    for record in registry_list:
        voter_id = record['voter_id']
        precint = record['precinct']
        voter_map[voter_id] = precint
    return voter_map

def audit_turnout(voter_map, cast_ballots):
    registery_set = set(voter_map)
    cast_ballots_set = set(cast_ballots)
    did_not_vote = registery_set - cast_ballots_set
    invalid_ballots = cast_ballots_set - registery_set
    return did_not_vote, invalid_ballots

def format_abstentions(voter_map, non_voter_set):
    sorted_ids = sorted(non_voter_set)
    report = [f'NO VOTE: ID #{vid} (Precinct: {voter_map[vid]})' for vid in sorted_ids]
    return report

registry = [
    {'voter_id': 1001, 'precinct': "North District"},
    {'voter_id': 1002, 'precinct': "South District"},
    {'voter_id': 1003, 'precinct': "West District"}
]

ballots = [1001, 1003, 5555]

voter_map = build_voter_map(registry)
did_not_vote, invalid_ballots = audit_turnout(voter_map, ballots)
report = format_abstentions(voter_map, did_not_vote)

print("Did Not Vote:", did_not_vote)
print("Invalid Ballots:", invalid_ballots)
print("Report:", report)
