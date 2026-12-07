#!/usr/bin/python
# -*- coding: utf8 -*-"

import random
from collections import namedtuple

MIN_RATING=1
MAX_RATING=5
MAX_DIST=MAX_RATING-MIN_RATING

Rating = namedtuple('Rating', ['rating', 'time'])

class RatingSet(object):

    def __init__(self):
        self.users = {}
        self.items = {}
        self.max_item = 0
        self.max_user = 0

    def AddRating(self, user, item, rating, time):
        if not user in self.users:
            self.users[user] = {}
        if not item in self.items:
            self.items[item] = {}

        if item in self.users[user]:
            print("ERROR: Duplicate rating for user=%s, item=%s: %s (time=%s) vs. %s (time=%s)" % (user, item, rating, time, self.users[user][item].rating, self.users[user][item].time))
            # Only overwrite if the rating is more recent
            if time < self.users[user][item].time:
                return
        elif user in self.items[item]:
            raise RuntimeError("Inconsistency in RatingSet: rating for user=%s, item=%s found in items, not in users." % (user, item))
        r = Rating(rating=rating, time=time)
        self.users[user][item] = r
        self.items[item][user] = r
        self.max_item = max(self.max_item, item)
        self.max_user = max(self.max_user, user)

    def RandomObject(self, nb_components):
        r = {}
        for i in range(nb_components):
            r[i] = Rating(rating=random.uniform(MIN_RATING, MAX_RATING), time=0)
        return r

    # Note: There are 3 useful things that look alike to explore for initialization:
    #  - a random user among existing one (potentially with some constraint, like variable probability depending on distance to already selected users - what about missing scores ?)
    #  - a random but realistic fake user (with int scores)
    #  - a random center (with float scores)
    # This currently implements the latter
    def RandomUser(self):
        return self.RandomObject(self.max_item)

    def RandomItem(self):
        return self.RandomObject(self.max_user)



def readRatings(filename):
    with open(filename, 'r') as f:
        content = [tuple(line.rstrip('\n').split('\t')) for line in f]
    result = RatingSet()
    for (user, item, rating, time) in content:
        result.AddRating(int(user), int(item), int(rating), int(time))
    return result
