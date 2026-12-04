class Solution:
    def countPairsOfConnectableServers(self, edges: List[List[int]], signalSpeed: int) -> List[int]:
        

        adj_list = defaultdict(list)

        for source, neighbor, dist in edges: 
            adj_list[source].append((neighbor, dist))
            adj_list[neighbor].append((source, dist))

        # sum up total number of valid servers 
        def dfs(neighbor: int, parent: int, running_total: int) -> int:
            valid = 0 
            if running_total % signalSpeed == 0: 
                valid = 1 
            
            for nxt, dist in adj_list[neighbor]: 
                if nxt != parent: 
                    valid += dfs(nxt, neighbor, running_total + dist)

            return valid 

        pairs = []
        for server in range(len(edges) + 1): 
            prev_valid = 0 
            server_pairs = 0 
            for neighbor, distance in adj_list[server]:  
                curr_valid = dfs(neighbor, server, distance)
                server_pairs += prev_valid * curr_valid 
                prev_valid += curr_valid 
            pairs.append(server_pairs)

        return pairs


        

                    

                
        