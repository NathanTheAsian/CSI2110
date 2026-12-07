import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;
import java.util.Objects;
import java.util.Random;

/** Additional verification by Nathan Ng, 300494064. */
public class HashTableVerification {
    private static int checks;

    private static void check(boolean condition, String message) {
        checks++;
        if (!condition) throw new AssertionError(message);
    }

    private static SteppingFunction[] steps() {
        return new SteppingFunction[] {new LinearProbeStep(), new QuadraticProbeStep(),
            new DoubleHashStep(), new QuadraticDoubleHashStep()};
    }

    private static void exercise(HashTable<Integer,Integer> table) {
        Map<Integer,Integer> expected = new HashMap<>();
        Random random = new Random(2110);
        for (int i = 0; i < 2000; i++) {
            int key = random.nextInt(20);
            if (random.nextInt(3) == 0) {
                table.remove(key);
                expected.remove(key);
            } else {
                Integer value = i % 7 == 0 ? null : i;
                if (table.put(key, value)) expected.put(key, value);
            }
            check(table.elements() == expected.size(), "Element count: " + table.type());
            for (int k = 0; k < 20; k++) {
                check(table.contains(k) == expected.containsKey(k), "Membership: " + table.type());
                check(Objects.equals(table.get(k), expected.get(k)), "Value: " + table.type());
            }
        }
    }

    private static void corpus(String file, int size) {
        ArrayList<String> words = new HashingTest().readFile(file);
        Map<String,Integer> expected = new HashMap<>();
        for (String word : words) expected.put(word, expected.getOrDefault(word, 0) + 1);
        ArrayList<HashTable<String,Integer>> tables = new ArrayList<>();
        for (SteppingFunction step : steps()) {
            tables.add(new ArrayHashTable<>(size, new StringHash(), new ReverseStringHash(), step));
        }
        tables.add(new ChainedHashTable<>(size, new StringHash()));
        for (HashTable<String,Integer> table : tables) {
            for (String word : words) {
                Integer count = table.get(word);
                check(table.put(word, count == null ? 1 : count + 1), "Corpus insertion failed");
            }
            check(table.elements() == expected.size(), "Corpus size");
            for (Map.Entry<String,Integer> entry : expected.entrySet()) {
                check(Objects.equals(table.get(entry.getKey()), entry.getValue()), "Corpus frequency");
            }
        }
    }

    public static void main(String[] args) {
        check(new LinearProbeStep().step(3, 5, 11) == 3, "Linear step");
        check(new QuadraticProbeStep().step(3, 5, 11) == 9, "Quadratic step");
        check(new DoubleHashStep().step(3, 5, 11) == 18, "Double step");
        check(new QuadraticDoubleHashStep().step(3, 5, 11) % 11 == 54 % 11, "Quadratic double step");
        for (SteppingFunction step : steps()) {
            // Constant hashes force every key onto the same probe sequence.
            exercise(new ArrayHashTable<>(11, key -> Long.MIN_VALUE, key -> 0, step));
            HashTable<Integer,Integer> table = new ArrayHashTable<>(11, key -> 0, key -> 0, step);
            check(table.put(1, 10) && table.put(2, 20), "Collision insertion");
            table.remove(1);
            check(table.put(2, 99) && table.elements() == 1 && table.get(2) == 99,
                    "Update beyond tombstone");
            check(table.put(3, 30) && table.elements() == 2, "Reuse tombstone");
            HashTable<Integer,Integer> one = new ArrayHashTable<>(1, key -> -1, key -> 0, step);
            check(one.put(1, 1) && !one.put(2, 2), "Full table");
            check(one.put(1, 3) && one.get(1) == 3, "Update full table");
            one.remove(1);
            check(one.put(2, 2) && one.get(2) == 2, "Reuse full table tombstone");
        }
        exercise(new ChainedHashTable<>(3, key -> Long.MIN_VALUE));
        corpus("TheOdysseyBook1.txt", 1009);
        corpus("TheAeneidBook1-3.txt", 4283);
        System.out.println("PASS: " + checks + " checks, including every corpus word frequency.");
    }
}
