import java.util.ArrayList;
import java.util.HashSet;
import java.util.Set;

/** Compare DFS results with connectivity after removing each individual road. */
public class CriticalRoadsCheck {
    private static boolean reachable(GridNetwork network, int source, int target,
                                     int removedU, int removedV) {
        if (!network.open[source] || !network.open[target]) return false;
        boolean[] seen = new boolean[network.vertexCount];
        int[] queue = new int[network.vertexCount];
        int head = 0, tail = 0;
        queue[tail++] = source;
        seen[source] = true;
        while (head < tail) {
            int u = queue[head++];
            if (u == target) return true;
            for (int i = 0; i < network.neighbors[u].length; i++) {
                int v = network.neighbors[u][i];
                if ((u == removedU && v == removedV)
                        || (u == removedV && v == removedU)) continue;
                if (network.open[v] && !seen[v]) {
                    seen[v] = true;
                    queue[tail++] = v;
                }
            }
        }
        return false;
    }

    public static void main(String[] args) {
        ArrayList<int[]> roads = new ArrayList<>();
        for (int v = 0; v < 9; v++) {
            if (v % 3 < 2) roads.add(new int[] {v, v + 1, 1});
            if (v / 3 < 2) roads.add(new int[] {v, v + 3, 1});
        }
        int checks = 0;
        for (int mask = 0; mask < 512; mask++) {
            GridNetwork network = new GridNetwork(3, 3, roads.toArray(new int[0][]),
                                                  new ListPartition(9));
            for (int v = 0; v < 9; v++) network.open[v] = (mask & (1 << v)) != 0;
            for (int source = 0; source < 9; source++) {
                for (int target = 0; target < 9; target++) {
                    Set<String> expected = new HashSet<>();
                    if (reachable(network, source, target, -1, -1)) {
                        for (int[] road : roads) {
                            if (!reachable(network, source, target, road[0], road[1]))
                                expected.add(road[0] + ":" + road[1]);
                        }
                    }
                    Set<String> actual = new HashSet<>();
                    for (int[] road : RoadAnalysis.criticalRoads(network, source, target)) {
                        if (road.length != 2 || road[0] >= road[1]
                                || !actual.add(road[0] + ":" + road[1]))
                            throw new AssertionError("Invalid or duplicate road");
                    }
                    if (!actual.equals(expected))
                        throw new AssertionError("mask=" + mask + " pair=" + source + ","
                                + target + " expected=" + expected + " actual=" + actual);
                    checks++;
                }
            }
        }
        int[][] chain = new int[399][3];
        for (int i = 0; i < chain.length; i++) chain[i] = new int[] {i, i + 1, 1};
        GridNetwork longest = new GridNetwork(1, 400, chain, new ListPartition(400));
        java.util.Arrays.fill(longest.open, true);
        if (RoadAnalysis.criticalRoads(longest, 0, 399).length != 399)
            throw new AssertionError("Maximum-length chain failed");
        System.out.println("Passed " + checks + " exhaustive comparisons and 400-vertex chain.");
    }
}
