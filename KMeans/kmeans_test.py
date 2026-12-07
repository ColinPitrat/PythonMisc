#!/usr/bin/python
# -*- coding: utf8 -*-"

import kmeans
import movielens
import unittest

class TestKMeans(unittest.TestCase):

    def testDistance(self):
        cases = {
            "no common rating": (
                {1: movielens.Rating(5, 0), 2: movielens.Rating(3, 0)},
                {3: movielens.Rating(5, 0), 4: movielens.Rating(3, 0)},
                2
            ),
            "simple zero": (
                {1: movielens.Rating(5, 0), 2: movielens.Rating(3, 0), 3: movielens.Rating(5, 0)},
                {1: movielens.Rating(5, 0), 2: movielens.Rating(3, 0), 4: movielens.Rating(1, 0)},
                0
            ),
            "simple non-zero": (
                {1: movielens.Rating(5, 0), 2: movielens.Rating(4, 0), 3: movielens.Rating(5, 0)},
                {1: movielens.Rating(1, 0), 2: movielens.Rating(2, 0), 4: movielens.Rating(1, 0)},
                3
            ),
        }
        for name, case in cases.iteritems():
            r = kmeans.distance(case[0], case[1])
            self.assertEqual(r, case[2], msg="In test case '%s': %s != %s" % (name, r, case[1]))

    def testAverageFailsWithNoObject(self):
        with self.assertRaises(RuntimeError):
            kmeans.average([])

    def testAverage(self):
        cases = {
            "single element": (
                [
                    {1: movielens.Rating(5, 0), 2: movielens.Rating(3, 0)}
                ],
                {1: movielens.Rating(5, 0), 2: movielens.Rating(3, 0)},
            ),
            "two elements": (
                [
                    {1: movielens.Rating(5, 0), 2: movielens.Rating(3, 0)},
                    {1: movielens.Rating(3, 0), 2: movielens.Rating(2, 0)}
                ],
                {1: movielens.Rating(4, 0), 2: movielens.Rating(2.5, 0)},
            ),
            "ignores time": (
                [
                    {1: movielens.Rating(5, 123456789), 2: movielens.Rating(3, 123498765)},
                    {1: movielens.Rating(3, 123451234), 2: movielens.Rating(2, 123454321)}
                ],
                {1: movielens.Rating(4, 0), 2: movielens.Rating(2.5, 0)},
            ),
        }
        for name, case in cases.iteritems():
            r = kmeans.average(case[0])
            self.assertEqual(r, case[1], msg="In test case '%s': %s != %s" % (name, r, case[1]))

    def testSameCenters(self):
        cases = {
            "empty current": (
                [],
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                False,
            ),
            "empty previous": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                [],
                False,
            ),
            "different": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                [
                  {1: movielens.Rating(4.0, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(2.5, 0), 2: movielens.Rating(3.5, 0)},
                ],
                False,
            ),
            "same": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                True,
            ),
        }
        for name, case in cases.iteritems():
            r = kmeans.same_centers(case[0], case[1])
            self.assertEqual(r, case[2], msg="In test case '%s': %s != %s" % (name, r, case[2]))

    def testObjectToClosestCenter(self):
        cases = {
            "2 objects, 2 centers": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                {
                  1: {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  2: {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                },
                {
                  1: 0,
                  2: 1,
                },
            ),
            "5 objects, 3 centers": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                  {1: movielens.Rating(0.0, 0), 2: movielens.Rating(0., 0)},
                ],
                {
                  1: {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  2: {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                  3: {1: movielens.Rating(3.0, 0), 2: movielens.Rating(3.0, 0)},
                  4: {1: movielens.Rating(0.5, 0), 2: movielens.Rating(5.0, 0)},
                  5: {1: movielens.Rating(4.5, 0), 2: movielens.Rating(1.5, 0)},
                },
                {
                  1: 0,
                  2: 1,
                  3: 0,
                  4: 1,
                  5: 0,
                },
            ),
        }
        for name, case in cases.iteritems():
            r = kmeans.object_to_closest_center(case[0], case[1])
            self.assertEqual(r, case[2], msg="In test case '%s': %s != %s" % (name, r, case[2]))


    def testCenterToOwnedObjects(self):
        cases = {
            "2 objects, 2 centers": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                ],
                {
                  1: {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  2: {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                },
                {
                  0: [1],
                  1: [2],
                },
            ),
            "5 objects, 3 centers": (
                [
                  {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                  {1: movielens.Rating(0.0, 0), 2: movielens.Rating(0., 0)},
                ],
                {
                  1: {1: movielens.Rating(3.5, 0), 2: movielens.Rating(2.5, 0)},
                  2: {1: movielens.Rating(1.5, 0), 2: movielens.Rating(4.5, 0)},
                  3: {1: movielens.Rating(3.0, 0), 2: movielens.Rating(3.0, 0)},
                  4: {1: movielens.Rating(0.5, 0), 2: movielens.Rating(5.0, 0)},
                  5: {1: movielens.Rating(4.5, 0), 2: movielens.Rating(1.5, 0)},
                },
                {
                  0: [1, 3, 5],
                  1: [2, 4],
                },
            ),
        }
        for name, case in cases.iteritems():
            r = kmeans.center_to_owned_objects(case[0], case[1])
            self.assertEqual(r, case[2], msg="In test case '%s': \n%s \n!= \n%s" % (name, r, case[2]))


if __name__ == '__main__':
    unittest.main()
