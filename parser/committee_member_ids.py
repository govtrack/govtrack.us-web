"""Resolve committee membership records to current legislators.

committee-membership-current keeps members after they leave Congress.
legislators-current does not. Looking those ids up with ``dict[key]`` raises
KeyError and aborts the whole committee parse.
"""


def build_person_id_map(legislators):
    """Map bioguide and thomas ids to GovTrack ids for current legislators.

    A thomas or bioguide id that is not in this map belongs to someone who is
    no longer in legislators-current.
    """
    person_id_map = {}
    for legislator in legislators:
        ids = legislator.get("id") or {}
        govtrack_id = ids.get("govtrack")
        if govtrack_id is None:
            continue
        for key in ("bioguide", "thomas"):
            member_id = ids.get(key)
            if member_id:
                person_id_map[member_id] = govtrack_id
    return person_id_map


def lookup_committee_member_id(member, person_id_map):
    """Return the GovTrack id for ``member``, or None when they are not current."""
    for key in ("bioguide", "thomas"):
        member_id = member.get(key)
        if member_id and member_id in person_id_map:
            return person_id_map[member_id]
    return None


def partition_committee_members(members, person_id_map):
    """Split membership records into ``(resolved, skipped)``.

    ``resolved`` keeps members who are in the map, in input order, as
    ``(member, govtrack_id)`` pairs. ``skipped`` is everyone else, including
    retired members whose thomas id is absent from legislators-current.
    """
    resolved = []
    skipped = []
    for member in members:
        govtrack_id = lookup_committee_member_id(member, person_id_map)
        if govtrack_id is None:
            skipped.append(member)
        else:
            resolved.append((member, govtrack_id))
    return resolved, skipped
