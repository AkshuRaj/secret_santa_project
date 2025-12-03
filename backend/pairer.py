# backend/pairer.py
import random
from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class Participant:
    name: str
    email: str
    group: Optional[str] = None
    wishlist: Optional[str] = None

def valid_assignment(giver: Participant, receiver: Participant) -> bool:
    if giver.email.lower() == receiver.email.lower():
        return False
    if giver.group and receiver.group and giver.group == receiver.group:
        return False
    return True

def make_pairs(participants: List[Participant], attempts: int = 10) -> Dict[str, str]:
    if len(participants) < 2:
        raise ValueError("Need at least 2 participants")

    # Try random pairing first
    for _ in range(attempts):
        receivers = participants[:]
        random.shuffle(receivers)
        mapping = {}

        ok = True
        for g, r in zip(participants, receivers):
            if not valid_assignment(g, r):
                ok = False
                break
            mapping[g.name] = r.name

        if ok:
            return mapping

    # Backtracking fallback
    allowed = {
        p.name: [r for r in participants if valid_assignment(p, r)]
        for p in participants
    }

    for name, options in allowed.items():
        if not options:
            raise ValueError(f"No valid recipients for {name}")

    givers = sorted(participants, key=lambda x: len(allowed[x.name]))
    assignment = {}
    used = set()

    def backtrack(i):
        if i == len(givers):
            return True

        giver = givers[i]
        options = allowed[giver.name][:]
        random.shuffle(options)

        for r in options:
            if r.name in used:
                continue
            assignment[giver.name] = r.name
            used.add(r.name)

            if backtrack(i + 1):
                return True

            used.remove(r.name)
            del assignment[giver.name]

        return False

    if backtrack(0):
        return assignment

    raise ValueError("No valid pairing found.")
