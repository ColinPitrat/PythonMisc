#!/usr/bin/python
# -*- coding: utf8 -*-"

from __future__ import print_function

import sys
import movielens

def distance(obj1, obj2):
    s = 0
    nb = 0
    for k in obj1:
        if k in obj2:
            s += abs(obj1[k].rating-obj2[k].rating)
            nb += 1

    # Assume an average distance if no common point
    if nb == 0:
        return 1.0*movielens.MAX_DIST/2
    return 1.0*s/nb


def distance2(obj1, obj2):
    s = 0
    nb = 0
    for k in obj1:
        if k in obj2:
            s += (obj1[k].rating-obj2[k].rating)**2
            nb += 1

    # Assume an average distance if no common point
    if nb == 0:
        return 1.0*movielens.MAX_DIST/2
    return 1.0*s/nb


def average(objects):
    if len(objects) == 0:
        raise RuntimeError("Cannot compute average of no object !")
    # A dict of object key to (sum_scores, nb_scores)
    r = {}
    for o in objects:
        for k, v in o.iteritems():
            if not k in r:
                r[k] = [0, 0]
            r[k][0] += v.rating
            r[k][1] += 1
    result = {k:movielens.Rating(rating=1.0*v[0]/v[1], time=0) for (k,v) in r.iteritems()}
    return result


def same_centers(centers, prev_centers):
    if len(centers) != len(prev_centers):
        return False
    # TODO: What about very close centers ? As we're using floats, we should care about an epsilon diff
    # On the other hand, if the algorithm converge it should produce the mean of the same users, probably
    # gone through in the same order so the centers should be exactly the same.
    # Still some tolerance would be cleaner.
    for c in centers:
        if c not in prev_centers:
            return False
    return True


def stable(u_centers, i_centers, prev_u_centers, prev_i_centers):
    return same_centers(u_centers, prev_u_centers) and same_centers(i_centers, prev_i_centers)


def object_to_closest_center(centers, objects):
    obj_center = {}
    for io, o in objects.iteritems():
        min_d = None
        for ic, c in enumerate(centers):
            d = distance2(o, c)
            if d < min_d or min_d is None:
                min_d = d
                obj_center[io] = ic
    return obj_center

def center_to_owned_objects(centers, objects):
    obj_center = object_to_closest_center(centers, objects)

    center_obj = {}
    for o, c in obj_center.iteritems():
        if not c in center_obj:
            center_obj[c] = []
        center_obj[c].append(o)
    return center_obj


def compute_new_centers(centers, objects):
    center_obj = center_to_owned_objects(centers, objects)
    new_centers = []
    for indices in center_obj.itervalues():
        new_centers.append(average([objects[io] for io in indices]))
    return new_centers


def kmeans_iter(rs, u_centers, i_centers):
    return compute_new_centers(u_centers, rs.users), compute_new_centers(i_centers, rs.items)


def kmeans(rs, k_users, k_items, max_iter=None):
    print("Running k-means with %s user classes and %s item classes." % (k_users, k_items))
    u_centers = [rs.RandomUser() for i in range(k_users)]
    i_centers = [rs.RandomItem() for i in range(k_items)]

    prev_u_centers = []
    prev_i_centers = []
    it = 0
    while not stable(u_centers, i_centers, prev_u_centers, prev_i_centers):
        c2u = center_to_owned_objects(u_centers, rs.users)
        c2i = center_to_owned_objects(i_centers, rs.items)
        clustering_to_image(rs, c2u, c2i, 'clustering_u%s_i%s_it%s.png' % (k_users, k_items, it))

        it += 1
        print("Running iteration %s" % it)
        prev_u_centers = u_centers
        prev_i_centers = i_centers

        u_centers, i_centers = kmeans_iter(rs, u_centers, i_centers)

        if max_iter and it > max_iter:
            break

    clustering_to_image(rs, c2u, c2i, 'clustering_u%s_i%s.png' % (k_users, k_items))
    return c2u, c2i


white =  [0xff, 0xff, 0xff, 0xff]
red =    [0xff, 0x00, 0x00, 0xff]
orange = [0xff, 0x60, 0x00, 0xff]
gold =   [0xff, 0xa0, 0x00, 0xff]
yellow = [0xff, 0xff, 0x00, 0xff]
green =  [0x00, 0xff, 0x00, 0xff]
black =  [0x00, 0x00, 0x00, 0xff]
# colors[0] cannot be used as ratings go from 1 to 5
colors = [white, red, orange, gold, yellow, green]
try:
    from PIL import Image
except ImportError:
    print("PIL package not found, generation of image will not be available", file=sys.stderr)
else:
    def clustering_to_image(rs, center_to_users, center_to_items, filename):
        size = (len(rs.items) + len(center_to_items), len(rs.users) + len(center_to_users))
        data = []
        nb_users = 0
        nb_items = 0
        for uc, users in center_to_users.iteritems():
            #print("User center: %s - Users: %s" % (uc, users))
            for u in users:
                nb_users += 1
                for ic, items in center_to_items.iteritems():
                    #print("Item center: %s - Items: %s" % (ic, items))
                    for i in items:
                        if nb_users == 1:
                            nb_items += 1
                        if i in rs.users[u]:
                            data.append(colors[rs.users[u][i].rating])
                        else:
                            data.append(white)
                    data.append(black)
            data.extend([black]*size[0])
        data = "".join([chr(comp) for color in data for comp in color])
        print("Len(data): %s (expected: %s as image is %sx%s - nb_items=%s, nb_users=%s)" % (len(data), size[0]*size[1]*4, size[0], size[1], nb_items, nb_users))
        img = Image.frombytes('RGBA', size, data)
        img.save(filename)


def play_a_bit():
    for suffix in ['1', '2', '3', '4', '5', 'a', 'b']:
        for ext in ['base', 'test']:
            fn = 'data/ml-100k/u%s.%s' % (suffix, ext)
            rs = movielens.readRatings(fn)
            print("Ratings for user 1 in %s:" % fn)
            for item, (rating, time) in rs.users[1].iteritems():
                print("%s: %s (%s)" % (item, rating, time))

def main():
    fn = 'data/ml-100k/u.data'
    rs = movielens.readRatings(fn)
    for i in range(10, 100, 10):
        c2u, c2i = kmeans(rs, i, i, max_iter=30)


if __name__ == '__main__':
    main()
