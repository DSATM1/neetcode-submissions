class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map_s_to_t = {}
        map_t_to_s = {}

        for cs, ct in zip(s, t):
            if cs in map_s_to_t and map_s_to_t[cs] != ct:
                return False
            if ct in map_t_to_s and map_t_to_s[ct] != cs:
                return False
            map_s_to_t[cs] = ct
            map_t_to_s[ct] = cs

        return True