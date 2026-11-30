# ==========================================================
# Problem    : Array Prototype Last
# URL        : https://leetcode.com/problems/array-prototype-last/
# Difficulty : Easy
# Category   : JavaScript
# Tags       : N/A
#
# Acceptance : 74.7%
# Likes      : 637  |  Dislikes: 29
#
# Language   : javascript
# Runtime    : 43  (beats 67.44869999999999%)
# Memory     : 55652000  (beats 20.503599999999967%)
# Submitted  : 1796028752
# Exported   : 2026-11-30 10:24:02 UTC
#
# Hints: Inside the Array.prototype.last function body, you have access to the "this" keyword. "this" is equal to the contents of the array in this case.
#   You can access elements in the array via this[0], this[1], etc. You can also access properties and method like this.length, this.forEach, etc.
# ==========================================================
/**
 * @return {null|boolean|number|string|Array|Object}
 */
Array.prototype.last = function() {
    if (this.length === 0) {
        return -1;
    } else {
        return this[this.length - 1];
    }
};

/**
 * const arr = [1, 2, 3];
 * arr.last(); // 3
 */
