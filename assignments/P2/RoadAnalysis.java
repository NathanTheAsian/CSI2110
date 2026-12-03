import java.util.ArrayList;
import java.util.Arrays;

/** finding critical roads using DFS based approach. */
public final class RoadAnalysis {
    private RoadAnalysis() { }

    //Return one {u,v} row per road critical for this pair, with u<v. 
     
    public static int[][] criticalRoads(GridNetwork network, int source, int target) {
        if (!network.open[source] || !network.open[target] || source == target) {
            return new int[0][2];
        }

        int[] parent = new int[network.vertexCount];
        int[] disc = new int[network.vertexCount];
        int[] low = new int[network.vertexCount];
        Arrays.fill(parent, -1);
        Arrays.fill(disc, -1); // An undiscovered vertex has not been visited.
        dfs(network, source, parent, disc, low, 0);

        if (disc[target] == -1) {
            return new int[0][2];
        }

        // Only bridges on the source-to-target tree path are critical for this pair.
        ArrayList<int[]> critical = new ArrayList<>();
        for (int v = target; v != source; v = parent[v]) {
            int u = parent[v];
            if (low[v] > disc[u]) {
                critical.add(new int[] {Math.min(u, v), Math.max(u, v)});
            }
        }
        return critical.toArray(new int[critical.size()][]);
    }

    /** Visit the entire reachable component and return the next discovery number. */
    private static int dfs(GridNetwork network, int u, int[] parent,int[] disc, int[] low, int time) {
        disc[u] = time++;
        low[u] = disc[u];

        // traverse adjacency list (neighbors)
        for (int i = 0; i < network.neighbors[u].length; i++) {
            int v = network.neighbors[u][i];
            if (!network.open[v]) {
                continue;
            }
            if (disc[v] == -1) {
                parent[v] = u;
                time = dfs(network, v, parent, disc, low, time);
                // Propagate the earliest ancestor reachable from the child's subtree.
                low[u] = Math.min(low[u], low[v]);
            } else if (v != parent[u] && disc[v] < disc[u]) {
                // A back edge provides a detour; the edge to our parent does not.
                low[u] = Math.min(low[u], disc[v]);
            }
        }
        return time;
    }
}
