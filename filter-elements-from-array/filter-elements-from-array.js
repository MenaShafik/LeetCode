# ==========================================================
# Problem    : Filter Elements from Array
# URL        : https://leetcode.com/problems/filter-elements-from-array/
# Difficulty : Easy
# Category   : JavaScript
# Tags       : N/A
#
# Acceptance : 85.5%
# Likes      : 835  |  Dislikes: 112
#
# Language   : javascript
# Runtime    : 41  (beats 86.00340000000003%)
# Memory     : 55896000  (beats 18.988600000000034%)
# Submitted  : 1795946799
# Exported   : 2026-11-29 16:18:28 UTC
#
# Hints: Start by declaring a new array which will eventually be returned.
#   In Javascript, there is the concept of "truthiness" and "falsiness". Values such as 0, undefined, null, and false are falsy. Most values are truthy: 1, {}, [], true, etc. In Javascript, the contents of if-statements don't need to be booleans. You can say "if ([1,2,3]) {}", and it's equivalent to saying 'if (true) {}".
#   Loop over each element in the array. If fn(arr[i], i) is truthy, push it to the array.
# ==========================================================
/**
 * @param {number[]} arr
 * @param {Function} fn
 * @return {number[]}
 */
var filter = function(arr, fn) {
    let newArray = [];

    for (let i = 0; i < arr.length; i++) {
        if (fn(arr[i], i)) {
            newArray.push(arr[i]);
        }
    }

    return newArray;
};
