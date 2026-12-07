"""Editable practice-exam content, based on the local CSI 2110 slide decks.

Run build.py in this directory to regenerate the PDFs and HTML index.
Prompts are original exercises; references use one-based source PDF pages.
"""

EXAMS = []

def exam(slug, title, source, minutes=60, conventions=''):
    item = dict(slug=slug, title=title, source=source, minutes=minutes,
                conventions=conventions, questions=[])
    EXAMS.append(item)
    return item

def q(e, title, marks, prompt, answer, refs):
    e['questions'].append(dict(title=title, marks=marks, prompt=prompt.strip(),
                               answer=answer.strip(), refs=refs))

e = exam('lec00-introduction', 'Lecture 00 - Introduction', 'lec00-introduction.pdf', 50)
q(e, 'Logical structure and implementation', 4, '''
(a) [2] Explain the difference between a logical data structure and its physical implementation. Give one example of a logical structure with two possible implementations.

(b) [2] An array stores references to Student objects. Does changing a field of one Student require shifting array elements? Explain.
''', '''
(a) [2] A logical structure describes relationships and supported operations; an implementation specifies how the data and links are stored. A linear list can use an array or linked nodes (one mark for the distinction, one for the example).

(b) [2] No. The reference remains in the same array cell while the referenced object's field changes. Shifting is relevant to changing the sequence's positions, not to mutating an object through a reference.
''', '8-13, 30-33')
q(e, 'Array insertion and deletion', 6, '''
An array of capacity 8 holds the logical list [8, 3, 6, 1, 9]. Unused cells are not part of the list.

(a) [3] Insert 7 at index 2. Show the resulting logical list and count the existing elements shifted. Do not count writing 7.

(b) [3] From that result, remove the element at index 4 while preserving order. Give the returned element, final list, and number of existing elements shifted.
''', '''
(a) [3] [8, 3, 7, 6, 1, 9]. Three existing elements shift right: 6, 1, and 9. Size becomes 6; capacity remains 8.

(b) [3] Return 1. The final list is [8, 3, 7, 6, 9]. Only 9 shifts left, so there is one shift. Size becomes 5.
''', '30-33')
q(e, 'Singly linked references', 8, '''
(a) [4] Initially head points to 2 -> 5 -> 8 -> null. Trace the following statements. Draw the reachable list after all four statements and identify the original or new nodes no longer reachable from head.
```
p = head.next
p.next = new Node(7, p.next)
head = head.next
p.next = p.next.next
```
(b) [4] Write addFirst(x) for a singly linked list with head, tail, and size fields. Handle an empty list and state which references change.
''', '''
(a) [4] p refers to the node containing 5. The successive lists are 2 -> 5 -> 8, then 2 -> 5 -> 7 -> 8, then 5 -> 7 -> 8, then 5 -> 8. Nodes 2 and 7 are no longer reachable from head.

(b) [4] A correct implementation is:
```
head = new Node(x, head)
if size == 0:
    tail = head
size = size + 1
```
The new node points to the old head. Tail changes only for the initially empty list. Award 2 for insertion, 1 for the empty case, 1 for the size update.
''', '34-38')
q(e, 'Doubly linked updates', 8, '''
A doubly linked list has permanent header and trailer sentinels. p is a valid data node, a = p.prev, and z is a newly allocated node.

(a) [4] Give the four link assignments that insert z immediately before p.

(b) [2] Give the two link assignments that unlink p from a doubly linked list.

(c) [2] Explain why these updates do not require traversing the list and how sentinels help at the ends.
''', '''
(a) [4] One mark per correct assignment:
```
z.prev = a
z.next = p
a.next = z
p.prev = z
```
(b) [2] p.prev.next = p.next; p.next.prev = p.prev. Optional clearing of p's own links is fine after these assignments.

(c) [2] The needed node references are already supplied. Sentinels provide a predecessor and successor even for the first and last data nodes, avoiding null-neighbour special cases.
''', '39-42')
q(e, 'Choose the storage representation', 8, '''
For each workload, choose an array, a singly linked list, or a doubly linked list. Give a reason tied to the dominant operation. Assume references to relevant nodes are already available where stated.

(a) [2] Repeatedly read the element at arbitrary index i.

(b) [2] Repeatedly prepend elements, with forward-only traversal and minimal link overhead.

(c) [2] Frequently remove a known node, including the last one, and traverse in both directions.

(d) [2] Explain why the statement "every linked-list insertion is constant time" is incomplete when the caller supplies only an index.
''', '''
(a) [2] Array: direct indexing gives constant-time access.

(b) [2] Singly linked list: prepend changes a fixed number of links and requires one next link per node.

(c) [2] Doubly linked list: prev and next support bidirectional traversal and local removal, including tail removal.

(d) [2] Finding the indexed location can require a traversal proportional to the index/list length. The link update is constant time only once the required node or predecessor is known.
''', '32-44')
q(e, 'What does a tail pointer buy?', 6, '''
For each operation below, state whether it can be done with a constant number of link operations or requires traversal in the worst case. Explain briefly. The singly linked list stores both head and tail.

(a) [2] Append an element.
(b) [2] Remove the first element.
(c) [2] Remove the last element of a list with at least two nodes.
''', '''
(a) [2] Constant link work: link tail.next to a new node, then update tail. For an empty list set both head and tail.

(b) [2] Constant link work: advance head. If the list becomes empty, also clear tail.

(c) [2] Traversal is required to find tail's predecessor, whose next must become null. A tail pointer gives the last node, not its predecessor.
''', '35-38')
q(e, 'Java references and generic elements', 6, '''
(a) [4] What are the values of a and b after this code? Explain the difference between the two assignments to b.
```
int[] a = {4, 9};
int[] b = a;
b[0] = 7;
b = new int[] {1, 2};
b[1] = 8;
```
(b) [2] Why can a generic list declared with element type String also be implemented using the same node structure as one declared with element type Integer? What changes and what stays the same?
''', '''
(a) [4] a is [7, 9]; b is [1, 8]. Initially a and b refer to the same array, so b[0] changes that shared array. Reassigning b makes it refer to a different array and does not change a's reference.

(b) [2] The element type changes, but the list's links and structural operations do not. A generic node stores a value of the type parameter plus a link to the next node; it need not know String- or Integer-specific behaviour.
''', '30-31, 43')
q(e, 'Repair an empty-list bug', 4, '''
This addLast method assumes head is non-null. Rewrite it to work for empty and nonempty singly linked lists. Only head is stored; there is no tail field. State the worst-case running time for a list of n elements.
```
p = head
while p.next != null:
    p = p.next
p.next = new Node(x, null)
```
''', '''
```
if head == null:
    head = new Node(x, null)
    return
p = head
while p.next != null:
    p = p.next
p.next = new Node(x, null)
```
[2] Correct empty case; [1] correct nonempty traversal/link; [1] O(n) worst-case time (constant time for an empty list).
''', '34-38')

e = exam('lec01-analysis', 'Lecture 01 - Analysis of algorithms', 'lec01-analysis of algorithms.pdf')
q(e, 'Meaning of asymptotic bounds', 4, '''
Mark each statement true or false and give a one-sentence reason. [1 each]

(a) If T(n) is O(n), then T(n) is also O(n^2).
(b) Saying T(n) is Omega(n) means T(n) is a best-case running time.
(c) Two algorithms in Theta(n^2) must take the same number of seconds.
(d) In the RAM model, reading one array cell is a constant-time operation.
''', '''
(a) True: for n >= 1, n <= n^2, so the larger upper bound also holds.
(b) False: Omega is a lower bound on a function; that function may describe best, average, or worst case.
(c) False: constants, lower-order terms, and machine details can differ.
(d) True under the lecture's RAM assumptions. [1 per correct verdict and explanation]
''', '17-18, 33-54, 62-68')
q(e, 'Order functions by growth', 6, '''
(a) [4] Put these functions in increasing asymptotic order. Group any that are Theta of one another:
1, log(n), n, n*log(n), n^2, 2^n, n!, log(n^3).

(b) [2] Classify 5n^3 + n^2*log(n) as belonging or not belonging to each of O(n^3), Omega(n^3), and Theta(n^3). Justify.
''', '''
(a) [4] 1 < {log(n), log(n^3)} < n < n*log(n) < n^2 < 2^n < n!. The logarithms differ by a constant factor of 3. Award 3 for ordering and 1 for grouping.

(b) [2] It belongs to all three. The cubic term supplies a lower bound, and log(n) <= n for n >= 1 supplies a cubic upper bound: 5n^3 <= f(n) <= 6n^3.
''', '50-53, 62-68')
q(e, 'Count comparisons and assignments', 8, '''
arrayMax initializes currentMax = A[0], then compares each A[i] with currentMax for i = 1,...,n-1, updating currentMax only when A[i] is larger. Count only comparisons A[i] > currentMax and assignments to currentMax, including its initialization.

(a) [3] Give both counts for A = [4, 1, 7, 3, 9, 2].
(b) [3] Give the best- and worst-case assignment counts for n distinct elements, with example input orders. How many key comparisons occur in either case?
(c) [2] Give tight best- and worst-case time bounds and explain why different assignment counts do not change the growth class.
''', '''
(a) [3] Five comparisons. Three assignments: initialize to 4, then update to 7 and 9.

(b) [3] Best: 1 assignment when the first value is largest, e.g. descending order. Worst: n assignments in increasing order. Both make n-1 key comparisons.

(c) [2] Both are Theta(n). Every input requires the full scan and each iteration does constant work. This count deliberately excludes loop-control operations.
''', '15-31, 56-57')
q(e, 'Prove bounds from the definitions', 8, '''
(a) [5] Prove 3n^2 + 7n + 5 is Theta(n^2) for positive integer n. Give explicit positive constants c0, c1, and n0.

(b) [3] Use the definition to prove n^2 is not O(n). Do not rely only on a graph or the phrase "grows faster".
''', '''
(a) [5] For n >= 1, 3n^2 <= 3n^2 + 7n + 5 <= 3n^2 + 7n^2 + 5n^2 = 15n^2. Thus c0=3, c1=15, n0=1 work. Award 2 per inequality and 1 for constants/domain.

(b) [3] Suppose n^2 <= c*n for every n >= n0. Choose an integer n > max(c,n0). Dividing by n > 0 would give n <= c, a contradiction. No such constants exist.
''', '36-49, 62-65')
q(e, 'Nested loops', 8, '''
For each fragment give the exact number of tick() calls and a tight time bound. tick() takes constant time. Assume n >= 1; for (b), n = 2^k. [4 each]
```
(a) for i = 1 to n:
        for j = 1 to i:
            tick()

(b) i = 1
    while i <= n:
        for j = 1 to n:
            tick()
        i = 2*i
```
''', '''
(a) [4] Sum from i=1 to n of i = n(n+1)/2 calls; Theta(n^2) time. Award 2 for the sum/count and 2 for the justified bound.

(b) [4] i takes 1,2,4,...,2^k: k+1 outer iterations. Calls = n(k+1) = n(log(n)+1). Time is Theta(n log(n)) as n grows. The inner loop runs n times each iteration, not i times.
''', '58-60, 79')
q(e, 'Improve prefix averages', 6, '''
For X = [6, 2, 10, 2], A[i] is the average of X[0] through X[i].

(a) [2] Compute A.
(b) [3] Write a Theta(n)-time algorithm for all prefix averages, using a running sum and real-number division.
(c) [1] Give auxiliary space excluding the output, and output space separately.
''', '''
(a) [2] A = [6, 4, 6, 5].

(b) [3]
```
sum = 0
for i = 0 to n-1:
    sum = sum + X[i]
    A[i] = sum / (i+1)   // real division
return A
```
One pass, constant work per element: Theta(n).

(c) [1] O(1) auxiliary space excluding A; Theta(n) output space.
''', '70-76')
q(e, 'A geometric amount of repeated work', 6, '''
Assume n = 2^k. An algorithm separately sums prefixes of lengths 1, 2, 4, ..., n, starting from sum=0 for each prefix, and outputs one average per prefix.

(a) [3] How many additions to sum does it perform in total? Simplify exactly.
(b) [2] Give a tight time bound. Explain why "log(n) prefixes, each costs at most n" gives a valid but loose upper bound.
(c) [1] How many outputs are produced?
''', '''
(a) [3] 1+2+4+...+2^k = 2^(k+1)-1 = 2n-1 additions.

(b) [2] Theta(n). O(n log(n)) is valid, but charges every prefix as though it had length n; most prefixes are much shorter.

(c) [1] k+1 = log(n)+1 averages, so Theta(log(n)) output space.
''', '77-91')
q(e, 'Predict scaling', 4, '''
Ignore constants and lower-order terms. When input size increases from 1024 to 2048, by what factor does each operation count change? Show the calculation. [2 each]

(a) n^2
(b) n*log(n)
''', '''
(a) [2] 2048^2 / 1024^2 = 4.

(b) [2] (2048*11)/(1024*10) = 22/10 = 2.2, since the logs are base 2. These are operation-count predictions, not guarantees about elapsed seconds.
''', '33-35, 50-53')

e = exam('lec02-stacks-queues-deques', 'Lecture 02 - Stacks, queues, and deques', 'lec02-stacks, queues, deques.pdf')
q(e, 'ADT behaviour', 4, '''
(a) [2] Explain LIFO and FIFO and name the corresponding ADT.
(b) [2] Give deque operations that implement stack push/pop and queue enqueue/dequeue. Use the back for insertion in both cases.
''', '''
(a) [2] LIFO: last inserted is first removed, a stack. FIFO: first inserted is first removed, a queue.
(b) [2] Stack: push = addLast, pop = removeLast. Queue: enqueue = addLast, dequeue = removeFirst.
''', '4-8, 27-28, 43-45')
q(e, 'Combined stack and queue trace', 6, '''
S and Q are initially empty. Show S from bottom to top and Q from front to back after the loop, after the next two lines, and after the final two lines. Also give the value returned by the final dequeue. [2 per checkpoint]
```
for x in [2, 4, 6]:
    S.push(x); Q.enqueue(x)
Q.enqueue(S.pop())
S.push(Q.dequeue())
Q.enqueue(S.pop())
r = Q.dequeue()
```
''', '''
After the loop: S=[2,4,6], Q=[2,4,6]. [2]

After the next two lines: pop 6 into Q, then dequeue 2 into S. S=[2,4,2], Q=[4,6,6]. [2]

After the final two lines: S=[2,4], Q=[6,6,2], r=4. [2]
''', '8, 28, 52')
q(e, 'Circular queue wraparound', 8, '''
A fixed-capacity queue has N=5, front index f=3, and size=3. Its logical contents are [A,B,C], stored at indices 3,4,0. Enqueue uses (f+size) mod N. Removed cells are cleared.

Perform enqueue(D), dequeue(), enqueue(E), enqueue(F), enqueue(G). A full queue rejects insertion without changing state.

(a) [5] After each operation give f, size, and the logical queue; include the returned value or error.
(b) [3] Give the final physical array at indices 0..4. Explain why f alone cannot distinguish a full queue from an empty one.
''', '''
(a) [5] One mark per row:
```
enqueue(D): f=3 size=4 [A,B,C,D]
dequeue():  f=4 size=3 [B,C,D] returns A
enqueue(E): f=4 size=4 [B,C,D,E]
enqueue(F): f=4 size=5 [B,C,D,E,F]
enqueue(G): f=4 size=5 unchanged; full error
```
(b) [3] Physical array = [C,D,E,F,B]. Front identifies a position but not how many cells belong to the queue; size distinguishes 0 from N occupied cells.
''', '30-34')
q(e, 'Match delimiters safely', 8, '''
(a) [3] Trace a delimiter-matching stack on "{[a+(b*c)]}". List the stack after each delimiter; ignore other characters.
(b) [2] At which delimiter must "([)]" be rejected, and why?
(c) [3] Write the essential algorithm, including both failure cases at a closing delimiter and the final condition. State worst-case time and auxiliary space for length n.
''', '''
(a) [3] Bottom to top: { ; {[ ; {[( ; {[ ; { ; empty. The expression is accepted.
(b) [2] Reject at the third character ')': the top is '[', not '('.
(c) [3] Push opening delimiters. On a closing delimiter, reject if the stack is empty or its popped opening delimiter has a different type. After the scan accept only if the stack is empty. O(n) time and O(n) worst-case auxiliary space. Award 1 for opening/closing handling, 1 for both rejection/final-empty rules, 1 for complexity.
''', '21-23')
q(e, 'Evaluate an expression with two stacks', 8, '''
Evaluate 18 - 4 * 3 + 8 / 2 using a value stack V and operator stack O. Multiplication/division take precedence over addition/subtraction; all are left-associative. Before pushing an operator, apply pending operators of equal or higher precedence.

(a) [6] Show V and O immediately after processing the incoming '+' and after processing the final number 2 but before the final drain. Then show each evaluation during the drain.
(b) [2] State the order in which the two operands must be popped when applying subtraction or division, and give the final result.
''', '''
(a) [6] Before '+' is pushed, apply 4*3=12 and 18-12=6. After '+': V=[6], O=[+]. After the final 2: V=[6,8,2], O=[+,/]. During drain: apply 8/2=4, giving V=[6,4], O=[+]; then 6+4=10, giving V=[10], O=[]. Award 2 for each checkpoint and 2 for drain.

(b) [2] Pop right operand first, then left, and compute left OP right. The result is 10.
''', '24-25')
q(e, 'Circular deque formulas', 6, '''
A deque uses capacity N>0, front index f, and size s. All N cells may be used.

(a) [2] Give the new front index and storage cell for addFirst(x).
(b) [2] Give the cell removed by removeLast() and the new size; does f change?
(c) [2] Give the full/empty checks and worst-case time for these operations when the array does not resize.
''', '''
(a) [2] If not full: f=(f-1+N) mod N; D[f]=x; s=s+1.
(b) [2] If not empty: j=(f+s-1) mod N; save D[j], clear it, decrement s, return the saved value. f need not change, even when the deque becomes empty.
(c) [2] Full iff s=N; empty iff s=0. Reject a full insertion; return null for empty removal under the slide ADT. Each operation is O(1).
''', '43-50')
q(e, 'Recent-call window', 6, '''
ping(t) counts calls in the inclusive interval [t-3000,t]; timestamps arrive in strictly increasing order.

(a) [3] Give the outputs for times 1, 100, 3001, 3002, 6002.
(b) [2] Write the queue update rule, taking care with the interval boundary.
(c) [1] Across m calls, explain why there are at most m dequeues, although one call can remove many entries.
''', '''
(a) [3] Outputs: 1, 2, 3, 3, 2. At 3001, time 1 is still included. At 6002 the interval starts at 3002, so 3002 and 6002 remain.
(b) [2] Enqueue t; while queue nonempty and first() < t-3000, dequeue. Return size. The test is strict '<', not '<='.
(c) [1] Every timestamp is enqueued once and can be dequeued only once, so total queue-operation work is O(m) and amortized work per call is O(1).
''', '40-41')
q(e, 'Repair a linked queue', 4, '''
A singly linked queue stores head, tail, and size. A dequeue implementation advances head and decrements size, but never changes tail.

(a) [2] Explain the defect when the last element is removed and give the missing update.
(b) [2] Why is inserting at the head and removing at the tail a poor implementation of this queue if only next links are available?
''', '''
(a) [2] After the last removal, head is null but tail incorrectly still refers to the removed node. After decrementing size, set tail=null if size==0 (or head==null).
(b) [2] Removing the tail requires finding its predecessor by traversal: O(n) worst case. Enqueue at tail and dequeue at head support O(1) operations with head and tail references.
''', '35-39')

e = exam('lec03-lists', 'Lecture 03 - Lists', 'lec03-list.pdf')
q(e, 'Indices are not positions', 4, '''
(a) [2] A list has n elements. Give the legal index range for get(i) and for add(i,x). Explain the difference.
(b) [2] A position p refers to the node holding B in [A,B,C]. If X is inserted before B, what happens to B's index and to p?
''', '''
(a) [2] get: 0 <= i < n. add: 0 <= i <= n, since insertion at n appends a new element.
(b) [2] B's index changes from 1 to 2; p still refers to the same position holding B. Positions survive neighbouring insertions.
''', '6-7, 17-19')
q(e, 'Count resizing copies', 6, '''
An initially empty array list has capacity 2. Append nine elements. Resize only when an append finds the current array full. Count copies of old elements, excluding writes of newly appended elements.

(a) [3] For doubling, list the append numbers that trigger resizing, the resulting capacities, and total copies.
(b) [3] Repeat when each resize adds exactly 2 to capacity.
''', '''
(a) [3] Resizes at appends 3,5,9; capacities become 4,8,16. Copy counts are 2,4,8, totalling 14.
(b) [3] Resizes at appends 3,5,7,9; capacities become 4,6,8,10. Copies = 2+4+6+8 = 20. For each part award 1 each for triggers, capacities, and copy total.
''', '13-15')
q(e, 'Amortized versus worst case', 8, '''
Consider m appends to an initially empty array list with capacity 1.

(a) [4] Use a summation to show why doubling capacity gives O(m) total time and O(1) amortized time per append.
(b) [2] State the worst-case time of one append to a list of n elements and explain why it does not contradict (a).
(c) [2] Give total and amortized costs if capacity instead grows by a fixed positive constant c.
''', '''
(a) [4] The copied capacities are 1,2,4,...,2^k with 2^k < m. Their sum is 2^(k+1)-1 < 2m. Adding m new-element writes and constant work per append gives O(m) total; divide by m to obtain O(1) amortized. Include both copies and ordinary append work.
(b) [2] O(n), when a full array must copy n elements. Amortized time averages the total cost of an entire operation sequence; it is not a per-operation worst-case guarantee.
(c) [2] The copied capacities form an arithmetic progression with Theta(m) terms of average size Theta(m): Theta(m^2) total, Theta(m) amortized.
''', '13-15')
q(e, 'Positional-list trace', 8, '''
Initially L=[A,B,C], and p is the position holding B. Execute:
```
q = L.addBefore(p, X)
r = L.addAfter(p, Y)
u = L.remove(q)
v = L.set(p, Z)
```
(a) [4] Give the list after every line.
(b) [2] Give u and v.
(c) [2] Which of p,q,r remain valid? Give the final indices of the valid positions.
''', '''
(a) [4] [A,X,B,C]; [A,X,B,Y,C]; [A,B,Y,C]; [A,Z,Y,C].
(b) [2] u=X; v=B.
(c) [2] p remains valid at index 1, now holding Z; r remains valid at index 2, holding Y. q is invalid after removal and must not be reused as a live position.
''', '17-23')
q(e, 'Sequence implementations', 8, '''
Give worst-case time bounds for each operation under (i) an array sequence whose position objects store current indices, and (ii) a doubly linked sequence whose positions are node references. Assume sufficient array capacity and a known valid position p. Explain each difference. [2 per row]

1. atIndex(i)
2. indexOf(p)
3. remove(p) from an arbitrary position
4. set(p,x), replacing only the element
''', '''
1. [2] Array O(1), linked O(n): indexing versus locating the indexed node by traversal.
2. [2] Array O(1), linked O(n): stored index versus counting nodes to p.
3. [2] Array O(n), linked O(1): array shifts and index updates versus local relinking.
4. [2] Both O(1): the position provides direct access to the element in either representation. No structural update occurs.
''', '25, 28-35')
q(e, 'Move-to-front encoding', 6, '''
Initially S=[1,2,3,4,5]. For each requested symbol, output its current zero-based index, remove it, and reinsert it at the front.

(a) [5] Process requests [4,2,4,4,1]. Show each output index and resulting sequence.
(b) [1] Why is a repeated request for the current first symbol cheap to encode conceptually?
''', '''
(a) [5]
```
4 -> 3 : [4,1,2,3,5]
2 -> 2 : [2,4,1,3,5]
4 -> 1 : [4,2,1,3,5]
4 -> 0 : [4,2,1,3,5]
1 -> 2 : [1,4,2,3,5]
```
(b) [1] Its current index is 0 and the logical order is unchanged. A special case can skip the remove/reinsert, though a generic implementation need not do so.
''', '26-27')
q(e, 'A position cache is not a rank cache', 6, '''
Move-to-front encoding maintains loc[x], a reference to the position of symbol x, in a sequence of m symbols.

(a) [2] After removing p=loc[x] and reinserting x with addFirst(x), what must happen to loc[x]?
(b) [2] For a doubly linked sequence, explain why one request can still cost O(m) despite constant-time access to p.
(c) [2] For an array sequence that maintains current indices, identify the expensive step and give the worst-case cost of n requests, excluding initialization.
''', '''
(a) [2] Set loc[x] to the new position returned by addFirst(x). The removed position is invalid.
(b) [2] indexOf(p) requires a traversal to find the current rank. Knowing p gives its node, not its index.
(c) [2] Removing/reinserting may shift Theta(m) positions and update their indices. A request is O(m) worst case, and n requests take O(nm) worst case. Cached positions do not remove rank-maintenance costs.
''', '27-36')
q(e, 'Avoid repeated indexing', 4, '''
An algorithm sums all values in a doubly linked sequence by calling get(i) for i=0,...,n-1. Each get locates the node by traversal.

(a) [2] Give the total time, with a summation or explanation.
(b) [2] Rewrite the traversal using first() and after(p) so that it takes linear time. after(last()) returns null.
''', '''
(a) [2] Theta(n^2): the visits accumulate like 1+2+...+n if searches start at the head. Even searching from the nearer end still gives a quadratic total.
(b) [2]
```
total = 0
p = L.first()
while p != null:
    total = total + p.element()
    p = L.after(p)
```
Each position is visited once, so Theta(n) time and O(1) auxiliary space.
''', '19, 34-35')

TREE = '''
Use this binary tree (a dash means a missing child):
```
Node   Left   Right
A      B      C
B      D      E
C      F      G
F      -      H
```
D, E, G, and H are leaves; A is the root.
'''
e = exam('lec04-trees', 'Lecture 04 - Trees and binary trees', 'lec04-tree and binary tree.pdf', 65)
q(e, 'Tree terminology', 4, TREE + '''
(a) [2] Give the depth of H, height of the tree, and ancestors of H.
(b) [2] Count internal nodes, leaves, and edges. Is the tree full? Explain.
''', '''
(a) [2] H has depth 3; the tree has height 3. H's ancestors are F,C,A.
(b) [2] Four internal nodes (A,B,C,F), four leaves (D,E,G,H), and seven edges. It is not full because F has only one child.
''', '8-20')
q(e, 'Four traversal orders', 6, TREE + '''
(a) [4] Give preorder, inorder, postorder, and breadth-first order. Visit left before right.
(b) [2] Which traversal naturally evaluates an expression tree? Explain why.
''', '''
(a) [4] Preorder: A,B,D,E,C,F,H,G.
Inorder: D,B,E,A,F,H,C,G.
Postorder: D,E,B,H,F,G,C,A.
Breadth-first: A,B,C,D,E,F,G,H.
(b) [2] Postorder: evaluate both operand subtrees before applying the operator at their parent. Inorder with parentheses is useful for printing, not directly computing, the expression.
''', '37-67')
q(e, 'Reconstruct a binary tree', 8, '''
A binary tree has distinct labels. Its preorder is M,F,B,H,T,P,W and its inorder is B,F,H,M,P,T,W.

(a) [5] Reconstruct the tree and explain how you locate the root and split its subtrees.
(b) [2] Give the postorder traversal.
(c) [1] Is the tree perfect? State its height.
''', '''
(a) [5] First in preorder is root M. Inorder splits into [B,F,H] and [P,T,W]. The left root is F with children B,H; the right root is T with children P,W.
```
Node   Left   Right
M      F      T
F      B      H
T      P      W
```
(b) [2] B,H,F,P,W,T,M.
(c) [1] Yes: every internal node has two children and all leaves have depth 2. Height = 2.
''', '14, 40-50')
q(e, 'Counting nodes and proving a property', 8, '''
(a) [2] Give the minimum and maximum number of nodes in a complete binary tree of height 4.
(b) [2] A full binary tree has 13 internal nodes. How many leaves and total nodes does it have?
(c) [4] Prove that every nonempty full binary tree satisfies leaves = internal nodes + 1 by counting edges in two ways.
''', '''
(a) [2] Minimum 2^4=16; maximum 2^5-1=31.
(b) [2] Leaves=14; total nodes=27.
(c) [4] Let I be internal nodes and L leaves. Each internal node contributes two child edges, so edges=2I. Any tree on I+L nodes has I+L-1 edges. Hence 2I=I+L-1 and L=I+1. Award 1 for each count, 1 for equality, 1 for conclusion.
''', '19-32')
q(e, 'Iterative preorder and space', 8, '''
(a) [5] Write iterative preorder for an arbitrary binary tree using a stack. Handle an empty tree and missing children. Explain the push order.
(b) [3] Give the running time, and compare worst-case auxiliary storage of recursive depth-first traversal with breadth-first traversal. Express the first in terms of height h.
''', '''
(a) [5]
```
if root == null: return
S.push(root)
while not S.isEmpty():
    v = S.pop()
    visit(v)
    if v.right != null: S.push(v.right)
    if v.left  != null: S.push(v.left)
```
Push right before left so the left child is popped first. Award 1 for empty handling, 2 for the loop/visit, 1 for child checks, 1 for order.
(b) [3] Theta(n) time. Recursive DFS uses O(h+1) stack space, up to O(n) for a chain. BFS uses O(n) worst-case queue space, attained on wide trees; a chain needs only O(1) queue space.
''', '47-59, 68')
q(e, 'Array representation', 6, '''
Use root index 0, left(i)=2i+1, and right(i)=2i+2.

(a) [3] Give all occupied indices and the minimum array length for a four-node tree that is a chain of right children.
(b) [2] For a complete tree of 10 nodes, give the parent and any existing children of the node at index 4.
(c) [1] Why can the array representation waste exponential space on a skewed tree?
''', '''
(a) [3] Indices 0,2,6,14. Minimum array length is 15, including the holes.
(b) [2] Parent=floor((4-1)/2)=1. Left child index 9 exists; right child index 10 does not, since valid occupied indices are 0..9.
(c) [1] A right chain of n nodes reaches index 2^n-2, requiring 2^n-1 cells despite only n stored nodes.
''', '75-77')
q(e, 'Expression trees and Euler tours', 6, '''
Consider the expression ((7-2)*(3+5)).

(a) [2] Draw its binary expression tree or list each operator's ordered children.
(b) [2] Give its postfix expression and value.
(c) [2] In an Euler tour that prints a fully parenthesized expression, what is printed before the left subtree, between subtrees, and after the right subtree at an operator node?
''', '''
(a) [2] Root * has left child - and right child +. The - node has children 7,2; the + node has children 3,5.
(b) [2] Postfix: 7 2 - 3 5 + *. Value=(7-2)*(3+5)=40.
(c) [2] Before left: '('. Between left and right: the operator. After right: ')'. At a leaf print its operand without recursive subtree visits.
''', '61-66')
q(e, 'General trees with binary links', 4, '''
A general ordered tree has root R with children A,B,C in that order. A has children D,E; C has child F. All other nodes are leaves.

Encode it using left-child/right-sibling links. List all non-null left and right links, and explain what each link type means. [4]
''', '''
Left links: R.left=A; A.left=D; C.left=F. [1]
Right links: A.right=B; B.right=C; D.right=E. [1]
All other links are null. [1]
Left means first child in the original tree; right means next sibling, not an original child. [1]
''', '79-81')

e = exam('lec05-heaps', 'Lecture 05 - Priority queues and heaps', 'lec05-priority and heap.pdf', 65)
q(e, 'Priority and total order', 4, '''
(a) [2] How does removeMin() in a priority queue differ from dequeue() in an ordinary queue?
(b) [2] Sort the keys (2,8), (1,9), (2,3), (1,4) in lexicographic order. Which entry would a min-priority queue return first?
''', '''
(a) [2] removeMin returns an entry with the smallest key; dequeue returns the earliest still-enqueued element. Priority order need not match arrival order.
(b) [2] (1,4), (1,9), (2,3), (2,8). The minimum is (1,4): compare first coordinate, then second to break ties.
''', '5-13')
q(e, 'Recognize a min-heap', 6, '''
All arrays below represent complete binary trees in level order.

(a) [4] Decide which are min-heaps. For each invalid array identify a parent-child violation.
H1=[2,5,4,9,7,6,8]; H2=[2,5,4,9,3,6,8].
(b) [2] Must a min-heap's array be globally sorted? Give a reason using H1.
''', '''
(a) [4] H1 is valid: each parent is <= its children. H2 is invalid because index 1 has value 5 and its child at index 4 has value 3.
(b) [2] No. Heap order constrains ancestor-child relations, not siblings or arbitrary array neighbours. In H1, 5 precedes 4 in the array even though 5>4.
''', '22-24')
q(e, 'Insert, then remove the minimum', 8, '''
Start with min-heap H=[3,7,5,12,9,8].

(a) [4] Insert 2. Show the array after appending and after every up-heap swap.
(b) [4] From the result, perform removeMin(). State the returned key; show the array after replacing the root with the last element and after every down-heap swap. Always swap with the smaller child.
''', '''
(a) [4] Append: [3,7,5,12,9,8,2]. Swap indices 6 and 2: [3,7,2,12,9,8,5]. Swap indices 2 and 0: [2,7,3,12,9,8,5].
(b) [4] Return 2. Move last key 5 to root and shrink: [5,7,3,12,9,8]. Swap indices 0 and 2: [3,7,5,12,9,8]. At index 2, the only child is 8, so stop.
''', '26-39')
q(e, 'Bottom-up construction', 8, '''
Build a min-heap from [9,4,7,1,3,6,2] using down-heap at internal indices floor(n/2)-1 down to 0. Use the smaller child.

(a) [5] Show the array after finishing each internal index.
(b) [3] Explain why bottom-up construction is O(n), even though one down-heap can take O(log n).
''', '''
(a) [5]
```
i=2: [9,4,2,1,3,6,7]
i=1: [9,1,2,4,3,6,7]
i=0: [1,3,2,4,9,6,7]
```
At i=0, first swap 9 with 1, then with 3. Award 1 each for the first two stages and 3 for the root's two swaps/final result.
(b) [3] Most nodes are near leaves. The number with height at least j is at most n/2^j, so total potential downward steps are at most sum(j>=1) n/2^j < n. Including constant per-node work gives O(n). Charging every node log n overestimates the work.
''', '41-53')
q(e, 'Implement down-heap', 8, '''
Write downHeap(A,i,n) for a min-heap stored in A[0..n-1]. Both child subtrees of i are already heaps. Handle zero, one, or two children; do not use indices >= n.

(a) [6] Give pseudocode that selects the smaller child and stops as soon as heap order is restored.
(b) [2] State the worst-case time and auxiliary space for your iterative implementation.
''', '''
(a) [6]
```
while 2*i+1 < n:
    j = 2*i+1
    if j+1 < n and A[j+1] < A[j]:
        j = j+1
    if A[i] <= A[j]: break
    swap(A[i], A[j])
    i = j
```
Award 1 for loop bounds, 2 for safe smaller-child selection, 1 for stop rule, 1 for swap, 1 for advancing i.
(b) [2] O(log n) worst-case time and O(1) auxiliary space. For a heap of height h, the downward walk has at most h steps.
''', '27-33')
q(e, 'Choose a priority queue', 6, '''
For an unsorted linked list, a sorted linked list with minimum at its head, and a binary heap, give the worst-case costs of insert, min, and removeMin. Assume enough heap-array capacity. [3]

Then choose an implementation for (a) very many insertions followed by one min query, and (b) frequent interleaved insert/removeMin operations. Justify both choices. [3]
''', '''
Costs (insert, min, removeMin):
Unsorted list: O(1), O(n), O(n).
Sorted list: O(n), O(1), O(1).
Heap: O(log n), O(1), O(log n). [1 per correct row]

(a) Unsorted list: n insertions plus one scan take O(n) total. [1]
(b) Heap: both changing operations have O(log n) worst-case cost, avoiding linear work on every insertion or minimum removal. [2]
''', '15-20, 39')
q(e, 'In-place heapsort', 6, '''
The array [9,7,8,1,3,2] is already a max-heap. Use it for ascending in-place heapsort.

(a) [4] Perform two extraction rounds. After each round show the restored heap prefix and sorted suffix separated by a vertical bar.
(b) [2] Give the overall worst-case time of heapsort, including construction, and its auxiliary space with iterative down-heap.
''', '''
(a) [4] Round 1: swap 9 with 2, then restore the length-5 heap: [8,7,2,1,3 | 9]. Round 2: swap 8 with 3, then restore the length-4 heap: [7,3,2,1 | 8,9]. Award 2 per round.
(b) [2] O(n) construction plus O(n log n) extraction gives O(n log n) overall. Iterative in-place heapsort uses O(1) auxiliary space.
''', '61-72')
q(e, 'Heap limitations', 4, '''
(a) [2] A student searches a min-heap for key k by going left if k is smaller than the current key and right otherwise. Explain why this is incorrect.
(b) [2] Give the worst-case cost of searching an ordinary binary min-heap for an arbitrary key, and the height of a nonempty heap with n entries.
''', '''
(a) [2] That branching rule requires the BST order property. Heap order gives no left-versus-right key ranges; either subtree can contain k.
(b) [2] O(n) worst-case search, because many or all entries may need inspection. Height is floor(log(n)) because the tree is complete.
''', '22-24')

e = exam('lec07-avl', 'Lecture 07 - AVL trees', 'lec07-AVL trees.pdf', 65,
         'Use balance factor BF = height(right) - height(left); an empty subtree has height -1 and a leaf has height 0. Keys are distinct.')
q(e, 'Check the AVL invariant', 4, '''
A BST has root 30; its left child 20 has children 10 and 25; its right child 40 has only a right child 50. All unmentioned children are null.

(a) [2] Give the height and balance factor of nodes 20,40,30.
(b) [2] Is this an AVL tree? State both the search-order and balance requirements.
''', '''
(a) [2] 20: height 1, BF=0. 40: height 1, BF=+1. 30: height 2, BF=0.
(b) [2] Yes. Every left-subtree key is smaller than its node's key and every right-subtree key is larger; at every node, the subtree heights differ by at most one.
''', '5-6')
q(e, 'Identify rotation cases', 6, '''
For each independent sequence, start with an empty AVL tree, insert the keys in order, identify the first imbalance as LL, LR, RL, or RR, and give the rotation(s) and final tree. [2 each]

(a) 30,20,10
(b) 30,10,20
(c) 10,30,20
''', '''
(a) [2] LL at 30: right rotation at 30.
(b) [2] LR at 30: left rotation at 10, then right rotation at 30.
(c) [2] RL at 10: right rotation at 30, then left rotation at 10.
All three yield root 20 with left child 10 and right child 30. Award 1 for case/rotations and 1 for the final tree per part.
''', '11-21')
q(e, 'Insertion with nonempty subtrees', 8, '''
Start with an AVL tree whose root is 50, left child is 30 with children 20 and 40, and right child is leaf 70. Insert 35.

(a) [2] Show the BST insertion position and identify z (lowest imbalanced ancestor), y, and x.
(b) [4] Draw the repaired tree, preserving every existing subtree.
(c) [2] Compare the repaired subtree's height with its height before insertion. Explain why further rotations above it are unnecessary for an AVL insertion.
''', '''
(a) [2] 35 becomes the left child of 40. z=50, y=30, x=40: LR.
(b) [4] New root 40; left child 30 with children 20 and 35; right child 50 with no left child and right child 70. All six keys appear once in BST order.
(c) [2] Height was 2 before insertion and is again 2 after repair. The repair restores the old subtree height, so ancestors see no net height increase. One restructuring (one or two rotations) suffices.
''', '23-28')
q(e, 'Deletion and upward repair', 8, '''
An AVL tree has these child links:
```
Node   Left   Right
40     20     60
20     10     30
10      5      -
60     50      -
```
5,30,50 are leaves. Delete 50.

(a) [3] Give the new heights of 60 and 40 before repair and identify the first imbalanced node and its rotation case.
(b) [3] Give the repaired tree.
(c) [2] Why can deletion, unlike insertion, require repairs at several ancestors? Give the worst-case update time.
''', '''
(a) [3] 60 becomes height 0. Before repair 40 has height 3 and BF=-2 (left height 2, right height 0). z=40, y=20, x=10: LL.
(b) [3] Rotate right at 40. New root 20; left child 10 with left child 5; right child 40 with children 30 and 60. Other links are null. New height is 2.
(c) [2] Repair can leave the subtree one level shorter than before deletion, so its parent can become imbalanced. There can be O(log n) repairs, each constant work, for O(log n) total update time including search.
''', '31-35')
q(e, 'Deletion when the taller child is balanced', 8, '''
The root is 30, its left child 20 has leaf children 10 and 25, and its right child is leaf 40. Delete 40.

(a) [2] Give BF(30) and BF(20) after deletion but before repair.
(b) [4] When choosing x from equal-height children of y, use the outer child aligned with z -> y. Identify x and draw the single-rotation result, including node 25.
(c) [2] Explain why choosing the rotation by following the deleted key's old search path is unreliable here.
''', '''
(a) [2] BF(30)=-2; BF(20)=0.
(b) [4] z=30, y=20, x=10 (outer/left child). Rotate right at 30: root 20, left child 10, right child 30 with left child 25 and no right child. The repaired tree is balanced.
(c) [2] Deletion shrinks a subtree; the taller side causing imbalance is the other side. Rebalancing must use current subtree heights and the tie convention, rather than the deleted key's path.
''', '13-21, 31-35')
q(e, 'Minimum size for a given height', 6, '''
Let N(h) be the minimum number of stored keys in an AVL tree of height h, with N(-1)=0 and N(0)=1.

(a) [2] Derive the recurrence for N(h).
(b) [2] Compute N(1) through N(5).
(c) [2] Explain how the recurrence implies height O(log n).
''', '''
(a) [2] N(h)=1+N(h-1)+N(h-2): one child must have height h-1, and the other can be as small as height h-2 while remaining balanced.
(b) [2] N(1)=2, N(2)=4, N(3)=7, N(4)=12, N(5)=20.
(c) [2] N(h) >= 2N(h-2), so every two levels require at least a doubling of minimum size. Thus N(h) grows exponentially with h and n >= N(h) implies h=O(log n).
''', '8-9')
q(e, 'Rotation pointer updates', 6, '''
Suppose z has a left child y and y has a right subtree B. A right rotation at z makes y the local root. Ignore external parent links for this question.

(a) [3] Give the pointer updates, including where B goes, and the returned local root.
(b) [2] Which of z and y must have its height recomputed first? Explain.
(c) [1] State the time of one rotation when heights are stored.
''', '''
(a) [3]
```
y = z.left
B = y.right
z.left = B
y.right = z
return y
```
The caller reconnects the returned root. If parent pointers exist, those also need updating, but were excluded here.
(b) [2] Recompute z first, then y: z is now y's child, so y's new height depends on z's new height.
(c) [1] O(1): a fixed number of references and stored heights change.
''', '18-21')
q(e, 'Compare ordered maps', 4, '''
Give worst-case search and insertion costs for (a) a sorted array and (b) an AVL tree, each with n entries. Explain which is preferable when searches and insertions are both frequent. [4]
''', '''
Sorted array: O(log n) search by binary search, O(n) insertion due to shifts. [1]
AVL: O(log n) search and O(log n) insertion. [1]
AVL is preferable for frequent interleaved searches and insertions because it maintains logarithmic update cost while retaining logarithmic lookup. [2]
''', '3, 35')

e = exam('lec08-24-trees', 'Lecture 08 - (2,4) trees', 'lec08-(2,4) trees.pdf', 65,
         'Use bottom-up repair. Split a four-key node by promoting its third key. External placeholders contain no entries; height counts edges to those placeholders. Omit placeholders in drawings unless asked.')
q(e, 'Node size and search ranges', 4, '''
(a) [2] How many keys and children does a 4-node have? What depth condition must a (2,4) tree satisfy?
(b) [2] A node stores [20,45]. Give the three ranges for keys in its children and indicate which child search(37) takes.
''', '''
(a) [2] Three keys and four children. All external placeholders must be at the same depth.
(b) [2] Left: keys <20; middle: 20<key<45; right: keys >45. Search(37) takes the middle child. Equality to a stored key terminates the search at the current node.
''', '6-12')
q(e, 'Search and inorder traversal', 6, '''
Root [20,40] has ordered children [5,10], [25,30], [50,60]. All these children have only external placeholder children.

(a) [2] List the visited key-containing nodes when searching for 30 and for 35; state success or failure.
(b) [2] Give the inorder key sequence.
(c) [2] Explain why a search does constant work per visited node and takes O(log n) total time.
''', '''
(a) [2] Both visit [20,40], then [25,30]. Search 30 succeeds there. Search 35 continues to that node's rightmost external child and fails.
(b) [2] 5,10,20,25,30,40,50,60.
(c) [2] At most three keys are inspected in a node. The balanced depth and branching of 2..4 give logarithmic height, so there are O(log n) visited levels.
''', '7-12')
q(e, 'An insertion that splits the root', 8, '''
Root [20,40,60] has ordered children [5,10], [25,30], [45,50], [65,70,80], all with external children. Insert 75, promoting the third key of any four-key node.

(a) [3] Show the first overflow and split, including the promoted key.
(b) [3] Show the parent overflow and final tree after all splits.
(c) [2] State the original and final height, including external placeholders.
''', '''
(a) [3] Rightmost child overflows to [65,70,75,80]. Promote 75, leaving [65,70] and [80]. Parent becomes [20,40,60,75].
(b) [3] Split that root by promoting 60. New root [60]; left child [20,40] has children [5,10], [25,30], [45,50]; right child [75] has children [65,70], [80].
(c) [2] Height increases from 2 to 3. All external placeholders move to the same new depth; no search-range order is lost.
''', '13-16')
q(e, 'Deletion by transfer', 8, '''
Root [20,40] has children [5], [25,30], [50], all with external children. Delete 5. If an adjacent sibling can donate, use transfer rather than fusion.

(a) [2] Identify the underflow and the donating sibling.
(b) [4] Show the key moved down from the parent, the key moved up from the sibling, and the final tree.
(c) [2] Explain why directly moving 25 into the empty left child while leaving parent key 20 unchanged would violate search order.
''', '''
(a) [2] The left child becomes an empty node. Its immediate right sibling [25,30] can donate.
(b) [4] Move parent separator 20 down to the empty node; move sibling's smallest key 25 up. Root becomes [25,40], with children [20], [30], [50]. Transfer the corresponding boundary child pointer as well (an external placeholder here).
(c) [2] The left child of separator 20 must contain only keys <20. Placing 25 there would violate that range. Transfer rotates through the parent to preserve order.
''', '17-20')
q(e, 'Deletion by fusion and root contraction', 8, '''
Root [30] has two children [10] and [50], each with external children. Delete 10.

(a) [4] Show the underflow, fusion, and root contraction.
(b) [2] State the new root and new height under the external-placeholder convention.
(c) [2] More generally, why can fusion propagate upward while a transfer finishes the underflow repair locally?
''', '''
(a) [4] Left child becomes empty. Sibling [50] cannot donate, since it has only one key. Fuse the empty node, separator 30, and [50] into [30,50]. The old root has no keys and one child, so remove it and make that child the root.
(b) [2] Root [30,50] with three external children. Height drops from 2 to 1.
(c) [2] Fusion removes a separator from the parent, possibly making the parent empty. Transfer replaces a parent key without reducing the parent's key count, and leaves both child nodes with valid sizes.
''', '19-23')
q(e, 'Delete an internal entry', 6, '''
Root [20,40] has children [5,10], [25,30], [50,60]. Delete 20 using its inorder successor.

(a) [4] Identify the successor, show the replacement and physical deletion, and give the final tree.
(b) [2] Is further repair necessary? Explain using node size rather than only saying the tree "looks balanced".
''', '''
(a) [4] Successor is 25, the smallest key in the middle child. Replace root key 20 by 25 and remove 25 from [25,30]. Final root [25,40], children [5,10], [30], [50,60].
(b) [2] No repair. The affected child still has one key (two external children), so it satisfies the minimum size. External depths are unchanged.
''', '17-19')
q(e, 'Height bounds', 6, '''
Let n count stored keys and h count edges from the root to external placeholders.

(a) [2] Give the minimum and maximum n for height h=3.
(b) [2] Derive the general bounds 2^h-1 <= n <= 4^h-1 by counting keys at each level.
(c) [2] Use those inequalities to bound h in terms of n and conclude a tight asymptotic height bound.
''', '''
(a) [2] Minimum 2^3-1=7; maximum 4^3-1=63.
(b) [2] Minimum: one key per internal node and two children, giving sum(i=0..h-1) 2^i = 2^h-1. Maximum: three keys per internal node and four children, giving 3*sum(i=0..h-1)4^i = 4^h-1.
(c) [2] log base 4 of (n+1) <= h <= log base 2 of (n+1). Thus h=Theta(log(n+1)), or Theta(log n) for growing nonempty trees.
''', '10-11')
q(e, 'Update complexity', 4, '''
(a) [2] In the worst case, how many nodes can split during one insertion? Why is each individual split constant work?
(b) [2] Give worst-case search, insertion, and deletion time bounds. Does constant work for one transfer or split imply a constant-time whole update?
''', '''
(a) [2] O(log n) nodes along the rootward path can split. Each node has at most four temporary keys and five children, so moving its entries and pointers takes O(1).
(b) [2] All three operations take O(log n) worst-case time. Search and possibly repeated splits/fusions traverse logarithmically many levels; local constant-time work does not imply a constant-time whole operation.
''', '12, 16, 22')

e = exam('lec09-graphs', 'Lecture 09 - Graphs', 'lec09-graphs.pdf', 60,
         'Graphs are simple: no self-loops or parallel edges. Directed edges are explicitly marked; otherwise edges are undirected.')
G9 = 'Let V={A,B,C,D,E} and E={AB,AC,BC,CD,DE} in an undirected graph.'
q(e, 'Basic graph language', 4, G9 + '''

(a) [2] Give the degree of each vertex and check the degree-sum identity.
(b) [2] Is the graph connected? Is it complete? Give one simple cycle.
''', '''
(a) [2] Degrees: A=2, B=2, C=3, D=2, E=1. Sum=10=2*5=2m.
(b) [2] Connected, since every vertex is reachable from the others. Not complete (e.g. AE is missing). A,B,C,A is a simple cycle.
''', '4-12')
q(e, 'Adjacency list and matrix', 6, G9 + '''

(a) [3] Write an adjacency list with neighbours alphabetized.
(b) [3] Write the adjacency matrix in vertex order A,B,C,D,E. Explain its diagonal and symmetry.
''', '''
(a) [3] A:B,C; B:A,C; C:A,B,D; D:C,E; E:D.
(b) [3]
```
    A B C D E
A   0 1 1 0 0
B   1 0 1 0 0
C   1 1 0 1 0
D   0 0 1 0 1
E   0 0 0 1 0
```
The diagonal is zero (no loops), and the matrix is symmetric because each edge is undirected.
''', '18, 20-23')
q(e, 'A directed graph', 8, '''
Let V={A,B,C,D} and directed edges be A->B, A->C, C->B, B->D, D->C.

(a) [4] Give in-degree and out-degree for every vertex, and verify both sums.
(b) [2] Give row B and column B of the adjacency matrix in order A,B,C,D, where row is source and column is destination.
(c) [2] Is there a directed path from C to D? From D to A? Justify.
''', '''
(a) [4] (in,out): A=(0,2), B=(2,1), C=(2,1), D=(1,1). Both sums are 5, equal to the number of edges.
(b) [2] Row B=[0,0,0,1]; column B=[1,0,1,0].
(c) [2] C->B->D is a path. No vertex has an edge into A, so there is no directed path from D to A.
''', '5, 8-12, 19, 22')
q(e, 'Compare representation costs', 8, '''
For an undirected graph with n vertices and m edges, compare edge list, adjacency list, and adjacency matrix.

(a) [3] Give space costs for all three.
(b) [3] Give the cost to enumerate all edges incident to v for all three.
(c) [2] Give the adjacency-test cost for a matrix and for adjacency lists when degrees are known and either endpoint's list may be scanned. Explain the latter bound.
''', '''
(a) [3] Edge list O(n+m); adjacency list O(n+m); matrix O(n^2).
(b) [3] Edge list O(m) scanning; adjacency list O(deg(v)) enumeration; matrix O(n) row scan. For an isolated vertex, the constant overhead is implicit.
(c) [2] Matrix O(1). Adjacency lists O(1+min(deg(u),deg(v))) by scanning the shorter list; the lecture writes O(min(deg(u),deg(v))) while suppressing constant overhead. Adjacency is symmetric, so either endpoint's list is usable.
''', '15-29')
q(e, 'Degree and edge-count reasoning', 8, '''
(a) [2] Can a simple undirected graph have degrees [3,3,3,2,2]? Explain.
(b) [2] What are the maximum edge counts for simple undirected and directed graphs on 8 vertices?
(c) [2] A connected undirected graph has 8 vertices and 7 edges. Must it be a tree? Justify.
(d) [2] Does every undirected graph with 8 vertices and 7 edges have to be connected? Give a counterexample description if not.
''', '''
(a) [2] No: the degree sum is 13, but it must be 2m and hence even.
(b) [2] Undirected: 8*7/2=28. Directed: 8*7=56.
(c) [2] Yes. A connected graph has a spanning tree with 7 edges; since the graph has only 7 edges, it equals that tree.
(d) [2] No. Take a complete graph on four vertices (6 edges), one separate edge (1 edge), and two isolated vertices: 8 vertices, 7 edges, disconnected.
''', '11-12; tree edge fact from lecture 04, pp. 19-20')
q(e, 'Choose a representation', 6, '''
(a) [3] A graph has one million vertices and about three million edges. Algorithms repeatedly enumerate each vertex's neighbours. Choose a representation and compare its storage growth with a matrix.
(b) [3] A small dense graph receives many areAdjacent(u,v) queries and memory is sufficient. Choose a representation and explain the query-time advantage.
''', '''
(a) [3] Adjacency lists: O(n+m), proportional here to a few million entries/references, with efficient neighbour enumeration. A matrix uses n^2=10^12 cells regardless of the small number of actual edges. Exact byte counts depend on representation.
(b) [3] Adjacency matrix: direct cell lookup is O(1), versus a scan of a possibly long adjacency list. Its O(n^2) storage is acceptable under the stated conditions and matches dense-graph scale.
''', '26-29')
q(e, 'Incidence matrix', 6, '''
For vertices A,B,C and directed edges e1=A->B, e2=C->B, e3=B->C, construct the incidence matrix with rows A,B,C and columns e1,e2,e3. Use -1 at the source and +1 at the destination.

(a) [4] Give the matrix.
(b) [2] Explain why each column sums to zero, and why opposite directed edges do not produce identical columns.
''', '''
(a) [4]
```
    e1 e2 e3
A   -1  0  0
B    1  1 -1
C    0 -1  1
```
(b) [2] Each edge has one source (-1) and one destination (+1). Reversing an edge swaps those signs, so the column is negated rather than unchanged.
''', '24')
q(e, 'Graph ADT operations', 4, G9 + '''

Let e be the edge CD. Give opposite(C,e), endVertices(e), and incidentEdges(C). Then remove vertex C and all its incident edges: list the remaining vertices and edges. [4]
''', '''
opposite(C,e)=D; endVertices(e)={C,D}. [1]
incidentEdges(C)={AC,BC,CD}. [1]
After removing C: vertices {A,B,D,E}; edges {AB,DE}. [2]
''', '13')

G10 = 'Use the undirected graph V={A,B,C,D,E,F,G}, E={AB,AC,BD,BE,CE,DF,EF}. G is isolated. Process neighbours alphabetically; a whole-graph traversal considers roots alphabetically.'
e = exam('lec10-traversals', 'Lecture 10 - Graph traversals', 'lec10-graph traversals.pdf', 65,
         'Use adjacency lists and alphabetical neighbour order. Mark vertices when discovered. Classify each undirected edge once.')
q(e, 'Spanning trees and forests', 4, G10 + '''

(a) [2] Give the connected components. Can one spanning tree cover the entire graph?
(b) [2] How many discovery edges will DFSAll or BFSAll produce? Explain the formula using the number of components.
''', '''
(a) [2] Components are {A,B,C,D,E,F} and {G}. No single spanning tree exists because the graph is disconnected.
(b) [2] n-c=7-2=5 discovery edges. Each component contributes its vertex count minus one; the isolated vertex contributes zero. The traversal forest spans every component.
''', '4-8, 23, 39')
q(e, 'Breadth-first search trace', 6, G10 + '''

Run BFS from A only.
(a) [2] Give the dequeue/visit order.
(b) [2] Give distance layers and the unreachable vertex.
(c) [2] List discovery edges and the remaining non-tree edges in A's component.
''', '''
(a) [2] A,B,C,D,E,F.
(b) [2] L0={A}, L1={B,C}, L2={D,E}, L3={F}; G is unreachable.
(c) [2] Discovery: AB,AC,BD,BE,DF. Non-tree: CE,EF. E is marked when B enqueues it, so C does not enqueue it again.
''', '30-42')
q(e, 'Depth-first search trace', 8, G10 + '''

Run recursive DFS from A only.
(a) [3] Give discovery order and finish order (the order recursive calls return).
(b) [3] Give all discovery edges and all back edges.
(c) [2] Give the root-to-C path in the DFS tree and explain whether it is a minimum-edge path in the original graph.
''', '''
(a) [3] Discovery: A,B,D,F,E,C. Finish: C,E,F,D,B,A.
(b) [3] Discovery edges: AB,BD,DF,FE,EC. Back edges: BE and AC, classified from descendant to ancestor as E->B and C->A. The graph itself remains undirected.
(c) [2] DFS path A,B,D,F,E,C has five edges. It is not minimum: AC is a direct one-edge path. DFS finds a path but does not guarantee minimum edge count.
''', '10-28, 41-42')
q(e, 'BFS paths and discovery marking', 8, G10 + '''

(a) [3] From the BFS rooted at A, list parent pointers for all reachable non-root vertices and reconstruct a shortest A-to-F path.
(b) [3] Explain why marking only when a vertex is dequeued can cause duplicate enqueues. Use vertex E in this graph.
(c) [2] If edges have unequal positive weights, does the BFS path necessarily have minimum total weight? Give a small numerical counterexample.
''', '''
(a) [3] parent(B)=A, parent(C)=A, parent(D)=B, parent(E)=B, parent(F)=D. Follow F,D,B,A backward and reverse: A,B,D,F, length 3.
(b) [3] B enqueues E; C is processed before E is dequeued. If E is still marked unvisited, C enqueues it again. Mark E immediately when it is first discovered/enqueued.
(c) [2] No. With edges S-T=10, S-U=1, U-T=1, BFS chooses the one-edge S-T route, while S-U-T has smaller total weight 2.
''', '33-42; weighted-path motivation in lecture 11, pp. 4-6')
q(e, 'Label all connected components', 8, '''
Write an algorithm that assigns each vertex of an undirected graph a component number, using BFS or DFS. The graph may have isolated vertices.

(a) [6] Give pseudocode with initialization, an outer loop, and a traversal that propagates the component label. Return the number of components.
(b) [2] Explain why calling a traversal from one arbitrary vertex is insufficient and why an isolated vertex still receives a label.
''', '''
(a) [6]
```
for v in V: component[v] = UNASSIGNED
count = 0
for s in V:
    if component[s] != UNASSIGNED: continue
    count = count + 1
    component[s] = count
    Q.enqueue(s)
    while not Q.isEmpty():
        u = Q.dequeue()
        for v in neighbours(u):
            if component[v] == UNASSIGNED:
                component[v] = count
                Q.enqueue(v)
return count
```
Award 1 initialization, 2 outer loop/new label, 2 correct discovery, 1 return/count.
(b) [2] A single traversal reaches only its source component. The outer loop starts a new traversal even for an isolated vertex, which is labelled before inspecting its empty adjacency list.
''', '5, 13, 23-25, 33')
q(e, 'Traversal complexity', 6, '''
(a) [3] Derive O(n+m) time for BFSAll on an adjacency-list graph, accounting for vertex work and edge incidences.
(b) [2] Give the bound using an adjacency matrix and explain what changes.
(c) [1] Give worst-case auxiliary space for labels, parents, and a queue, excluding graph storage.
''', '''
(a) [3] Initialization and processing contribute O(n). Summing all adjacency-list lengths gives 2m for an undirected graph, so edge scanning is O(m). Discovery marking ensures each vertex is enqueued at most once: O(n+m) overall.
(b) [2] O(n^2), since each of n visited vertices scans a row of n entries even if few edges exist.
(c) [1] O(n), including arrays and a queue that can hold a linear number of vertices.
''', '24, 40')
q(e, 'Reason about traversal trees', 6, '''
For each statement, say true or false and justify. The graph is undirected, and levels refer to a BFS rooted in one connected component. [2 each]

(a) Every edge joins vertices whose BFS levels differ by at most one.
(b) A non-tree DFS edge can join two vertices in unrelated completed DFS branches.
(c) Any discovery-edge tree produced by BFS or DFS is necessarily a minimum-weight spanning tree.
''', '''
(a) [2] True. If u is at distance d and uv is an edge, v is reachable in at most d+1 edges; apply the same argument in reverse.
(b) [2] False for recursive undirected DFS. A non-tree edge connects ancestor and descendant. An edge into an unvisited branch would have caused DFS to discover that branch before returning.
(c) [2] False. Traversal order does not optimize edge weights; it only ensures reachability and a spanning discovery tree within a component.
''', '23, 39-42')
q(e, 'Choose BFS or DFS', 4, '''
(a) [2] You need a route with the fewest doors through an unweighted maze. Which traversal gives that guarantee, and how do you recover the route?
(b) [2] You only need to determine whether a route exists and want to explore one branch deeply before backtracking. Which traversal fits, and what structure supports it?
''', '''
(a) [2] BFS, because layers correspond to minimum edge counts. Store a parent on discovery and follow parent pointers backward from the destination.
(b) [2] DFS, supported by recursion or an explicit stack. Backtracking returns to the most recent unfinished branch.
''', '25-28, 39-42')

G11 = 'Directed edges (source,destination,weight): (S,A,4), (S,B,1), (B,A,2), (B,C,5), (A,C,1), (A,D,7), (C,D,3), (C,E,6), (D,E,1). Vertices are S,A,B,C,D,E.'
e = exam('lec11-shortest-paths', 'Lecture 11 - Shortest paths', 'lec11-shortest paths.pdf', 65,
         'Use Dijkstra with strict-improvement relaxation and stored parent pointers. Break equal tentative-distance ties alphabetically. INF means unreachable so far.')
q(e, 'What shortest means', 4, '''
(a) [2] Distinguish minimum number of edges from minimum total path weight. When does BFS solve both problems?
(b) [2] State the key edge-weight assumption for Dijkstra. Does the assumption permit zero-weight edges?
''', '''
(a) [2] Edge count counts hops; path weight sums edge weights. BFS minimizes both when all edges have the same nonnegative weight (in particular, all weight 1).
(b) [2] Edge weights must be nonnegative for the standard guarantee. Zero-weight edges are allowed. Strictly positive weights are not necessary.
''', '4-8')
q(e, 'Relaxation and parents', 6, '''
A settled vertex u has D(u)=6. Its outgoing edges are u->v of weight 3 and u->w of weight 5. Both v and w remain in the priority queue, with D(v)=10 and D(w)=8.

(a) [3] Give the new labels and identify which parent changes.
(b) [2] Give the priority-queue update needed for any improvement.
(c) [1] Under strict-improvement relaxation, what happens to a parent if a newly found path has exactly the same weight as the current label?
''', '''
(a) [3] Candidate to v is 6+3=9<10: set D(v)=9 and parent(v)=u. Candidate to w is 6+5=11>8: leave D(w)=8 and its parent unchanged.
(b) [2] Decrease v's key in the queue to 9 and restore the heap order, usually by up-heap via its stored entry/locator.
(c) [1] Leave the existing label and parent unchanged. Other tie conventions can work, but this exam specifies strict improvement.
''', '17-18')
q(e, 'Full Dijkstra trace', 8, G11 + '''

Run Dijkstra from S.
(a) [6] After each vertex is removed from the queue and its outgoing edges are relaxed, give all labels in order (S,A,B,C,D,E). Include the removal order.
(b) [2] Give the final parent of each non-source vertex.
''', '''
(a) [6] One mark per row:
```
removed     S  A  B  C   D   E
S           0  4  1  INF INF INF
B           0  3  1  6   INF INF
A           0  3  1  4   10  INF
C           0  3  1  4   7   10
D           0  3  1  4   7   8
E           0  3  1  4   7   8
```
(b) [2] parent(B)=S; parent(A)=B; parent(C)=A; parent(D)=C; parent(E)=D.
''', '8-18, 27-37')
q(e, 'Recover paths and handle unreachable vertices', 8, G11 + '''

(a) [3] Reconstruct a shortest S-to-E path and verify its cost by summing edges.
(b) [3] Add an isolated vertex F. Give D(F), parent(F), and a safe path-reconstruction rule for a destination with an infinite distance.
(c) [2] Explain why using incoming edges as if they were outgoing would change the problem on a directed graph.
''', '''
(a) [3] S->B->A->C->D->E, cost 1+2+1+3+1=8. Reverse the chain E,D,C,A,B,S from parent pointers.
(b) [3] D(F)=INF and parent(F)=null. First check whether the distance is finite; if not, report "no path". Otherwise follow parents to S and reverse. Do not report the singleton [F] as a path from S.
(c) [2] A directed edge permits travel only from its source to its destination. Reversing it can create routes that are absent in the given graph.
''', '6, 18, 27')
q(e, 'Why extracting the minimum is safe', 8, '''
Let delta(s,v) be the true shortest distance. All edge weights are nonnegative. Assume settled vertices have correct distances, and let v be the next vertex with minimum tentative distance.

(a) [3] On a shortest s-to-v path, let b be the first unsettled vertex and a its predecessor. Explain why relaxing a ensures D(b)=delta(s,b).
(b) [3] Use minimum selection and nonnegative weights to derive D(v)=delta(s,v). Your argument must also allow zero-weight edges and tied labels.
(c) [2] Why is it too strong to claim that every vertex before v on every shortest path must already be settled?
''', '''
(a) [3] a is settled, so D(a)=delta(s,a). Shortest-path prefixes are shortest, hence relaxing a->b gives D(b) <= delta(s,a)+w(a,b)=delta(s,b). Tentative finite labels are actual path costs, so D(b) >= delta(s,b); equality follows.
(b) [3] Minimum selection gives D(v) <= D(b). Nonnegative remaining edges give delta(s,b) <= delta(s,v), and actual-path labels give delta(s,v) <= D(v). Thus D(v) <= D(b)=delta(s,b) <= delta(s,v) <= D(v); all are equal.
(c) [2] Zero-weight edges can produce ties. For example S->B=1, B->A=0, S->A=1: alphabetical tie-breaking can settle A before B, even though S,B,A is also a shortest path. The proof needs non-strict inequalities, not a strict earlier-settlement claim.
''', '7, 20-21 (the proof here explicitly handles zero-weight ties)')
q(e, 'A negative-edge counterexample', 6, '''
Consider directed edges S->A=2, S->B=5, B->A=-4. There is no negative cycle.

(a) [3] Run the standard Dijkstra version that never changes a settled vertex. Give its reported distance to A and the true distance.
(b) [2] Identify the step in Dijkstra's correctness reasoning that fails.
(c) [1] Does Dijkstra fail on every graph containing a negative edge, or does the example establish a different conclusion?
''', '''
(a) [3] After S, labels are A=2 and B=5. A settles first at 2. B later offers cost 5-4=1, but A is already settled. Reported 2; true shortest distance is 1 via S,B,A.
(b) [2] A path prefix can have greater weight than the full path once a negative edge is appended. The nonnegative-weight inequality used to justify permanent settlement fails.
(c) [1] It shows the algorithm is not guaranteed correct with negative edges; some such inputs may still happen to work.
''', '8, 20-21')
q(e, 'Representation and queue costs', 6, '''
For n vertices and m edges, derive or explain these bounds:

(a) [3] Adjacency lists plus a binary heap with efficient decreaseKey.
(b) [2] Adjacency lists plus an unsorted array/sequence of unsettled vertices, with direct label updates.
(c) [1] Which of these two choices gives the better asymptotic bound for a dense simple graph with m=Theta(n^2)?
''', '''
(a) [3] O(n) initialization, n extractions at O(log n), and at most O(m) relaxations/updates at O(log n): O((n+m)log n).
(b) [2] Minimum selection scans remaining vertices, totalling O(n^2); edge scans/updates take O(m). Total O(n^2+m), which is O(n^2) for a simple graph.
(c) [1] The unsorted-sequence version: O(n^2), versus O(n^2 log n) for the specified heap version.
''', '23-26')
q(e, 'A priority-queue implementation bug', 4, '''
A programmer improves D(v) in a separate distance array but does not update the key stored in the heap entry for v.

(a) [2] Explain how this breaks Dijkstra's selection rule.
(b) [2] Give a repair using the lecture's locator/entry-reference approach and state why changing a key alone is not enough for a binary heap.
''', '''
(a) [2] The heap may still rank v by its old, larger key, so it can extract another vertex that does not have minimum current tentative distance.
(b) [2] Locate v's heap entry through a stored reference, change its key, and up-heap it, updating any locator positions during swaps. A smaller key can violate the parent-child heap order and must be repositioned.
''', '18, 23')

G12 = 'Use the connected undirected graph with vertices A,B,C,D,E,F and weighted edges AB=4, AC=2, BC=1, BD=5, CD=8, CE=10, DE=2, DF=6, EF=3.'
e = exam('lec12-mst', 'Lecture 12 - Minimum spanning trees', 'lec12-minimum spanning tree.pdf', 70,
         'For equal weights, order edges by their alphabetized endpoint pair. Prim starts at A and breaks equal vertex-key ties alphabetically. Weights may be negative unless a question says otherwise.')
q(e, 'What an MST optimizes', 4, '''
(a) [2] Define a minimum spanning tree and state how many edges it has on n vertices.
(b) [2] Does an MST necessarily give shortest paths from a chosen source? Use triangle AB=2, AC=3, BC=2 to justify your answer from source A.
''', '''
(a) [2] A connected, acyclic spanning subgraph with minimum total edge weight among spanning trees; it has n-1 edges.
(b) [2] No. The MST uses AB and BC, total 4. Its A-to-C path costs 4, whereas the direct edge AC costs 3. Minimum total tree cost and shortest source paths are different objectives.
''', '4-8, 14')
q(e, 'Prim key updates', 6, '''
Prim has already selected S={A,B}. An unselected vertex C currently has key 7 and parent A. A newly selected vertex B has edge B-C of weight 3 and shortest-path distance 12 from A in the original graph.

(a) [2] What should Prim set for C's key and parent?
(b) [2] What candidate would Dijkstra use from B instead?
(c) [2] Define exactly what Prim's key for an unselected vertex represents.
''', '''
(a) [2] key(C)=3, parent(C)=B.
(b) [2] Candidate distance=12+3=15. Dijkstra compares that total path cost with C's current distance.
(c) [2] The smallest weight of a single edge connecting the vertex to any vertex already in the selected set S. It is not a total path length from the start.
''', '10-14')
q(e, 'Run Prim', 8, G12 + '''

Run Prim from A.
(a) [5] List vertices in extraction order and, for each non-root vertex, its chosen parent edge and key at extraction.
(b) [2] Give the MST's total weight.
(c) [1] Immediately after C is processed, what are the tentative keys of B,D,E,F?
''', '''
(a) [5] A first (key 0, no parent edge), then C via AC=2, B via BC=1, D via BD=5, E via DE=2, F via EF=3. One mark per non-root selection with its edge/key.
(b) [2] Total=2+1+5+2+3=13.
(c) [1] After C: B=1, D=8, E=10, F=INF. Later B improves D to 5; D improves E to 2 and F to 6; E improves F to 3.
''', '10-29')
q(e, 'Run Kruskal', 8, G12 + '''

(a) [5] Process edges in increasing weight order, breaking ties by endpoint pair. For each considered edge until the tree is complete, give accept/reject and the connected clusters after acceptance.
(b) [2] Identify the first rejected edge and explain why it would make a cycle.
(c) [1] Give the final weight and compare with Prim.
''', '''
(a) [5] Start with six singletons.
BC=1: accept -> {B,C}, {A}, {D}, {E}, {F}.
AC=2: accept -> {A,B,C}, {D}, {E}, {F}.
DE=2: accept -> {A,B,C}, {D,E}, {F}.
EF=3: accept -> {A,B,C}, {D,E,F}.
AB=4: reject.
BD=5: accept -> {A,B,C,D,E,F}; stop at five edges.
(b) [2] AB is first rejected: A and B are already connected through A-C-B, so adding AB would close a cycle.
(c) [1] Weight=13, matching Prim.
''', '40-55')
q(e, 'Cut and cycle properties', 8, G12 + '''

(a) [3] For cut {A,B,C} | {D,E,F}, list crossing edges and identify a safe minimum edge.
(b) [3] Use a cycle to show that CE cannot occur in any MST of this graph.
(c) [2] If a cut has several equal minimum-weight edges, must each be present in every MST? Give a counterexample.
''', '''
(a) [3] Crossing edges: BD=5, CD=8, CE=10. BD is the unique minimum, so it is in every MST.
(b) [3] Cycle C-D-E-C has weights 8,2,10. CE is uniquely heaviest. If a spanning tree contained CE, removing it creates a cut; another edge of this cycle crosses that cut and is cheaper, giving a lower-weight spanning tree.
(c) [2] No. In a triangle with all weights 1, each edge is a minimum across a relevant cut and belongs to some MST, but any pair of edges is an MST. No individual edge is in every MST.
''', '30-35')
q(e, 'Exchange proof', 6, '''
Let e be a minimum-weight edge across a cut of a connected weighted graph. Prove that some MST contains e.

Your proof should start with an MST T that does not contain e, add e, identify a suitable edge f to remove, and compare weights. Explain why f must cross the same cut. [6]
''', '''
Take any MST T. If it contains e, done. Otherwise adding e creates a cycle, formed by e and the unique path in T between e's endpoints. [2]
Those endpoints lie on opposite sides of the cut, so their T-path has another crossing edge f. Remove that f from the cycle; the result T' is still connected and acyclic, hence a spanning tree. [2]
Because e is a minimum crossing edge, w(e)<=w(f). Thus w(T')=w(T)+w(e)-w(f)<=w(T). Minimality of T forces equality; T' is an MST containing e. [2]
''', '30, 32-35')
q(e, 'Partitions and Kruskal complexity', 6, '''
Use the lecture's partition implementation: each cluster is a linked sequence, every vertex points to its cluster, and union moves the smaller cluster into the larger.

(a) [2] Give find and union costs for cluster sizes a and b.
(b) [2] Explain why each vertex's cluster reference changes at most O(log n) times.
(c) [2] Combine all unions with sorting or heap-processing m edges to give Kruskal's overall bound.
''', '''
(a) [2] find is O(1); union is O(min(a,b)), updating references only in the smaller cluster.
(b) [2] Whenever a vertex moves, its new cluster has at least twice its old size. It can double from 1 to at most n only floor(log n) times.
(c) [2] All reference updates total O(n log n); edge ordering/processing costs O(m log m). Overall O(n+m log m+n log n), usually written O(m log m+n log n), or O((n+m)log n) for simple graphs with n>=2.
''', '57-61')
q(e, 'Negative weights and disconnection', 4, '''
(a) [2] Do negative edge weights invalidate Prim or Kruskal? Explain by referring to what their correctness arguments compare.
(b) [2] What should Kruskal return on a graph with c connected components, and how many edges will that result contain?
''', '''
(a) [2] No. Cut and exchange arguments compare relative edge weights; they do not require nonnegative path lengths. Prim and Kruskal remain valid for negative weights.
(b) [2] A minimum spanning forest, with one MST for each connected component, including isolated vertices. It contains n-c edges; no single spanning tree exists if c>1.
''', '30-35, 43, 59')

e = exam('lec13-hashing', 'Lecture 13 - Hash tables', 'lec13-Hash.pdf', 65,
         'All table indices are zero-based. Probe counts include the final successful or empty cell. EMPTY means never occupied; AVAILABLE is a deletion tombstone.')
q(e, 'Hash function architecture', 4, '''
(a) [2] Distinguish a hash-code map from a compression map, including their output ranges.
(b) [2] Why can a hash table use much less memory than a direct-address table, and what new problem must it handle?
''', '''
(a) [2] A hash-code map converts a key to an integer, not necessarily a legal table index. A compression map converts that integer to an index in 0..N-1.
(b) [2] Direct addressing reserves a cell for every possible key in the universe. A hash table uses a smaller array sized for the actual population, but distinct keys can map to the same cell, requiring collision handling.
''', '7-14')
q(e, 'Hash-code calculations', 6, '''
Use character codes a=97, b=98. Ignore integer overflow.

(a) [2] Compute the component-sum hash codes for "ab" and "ba".
(b) [2] Compute their polynomial codes with base 31: code(xy)=31*code(x)+code(y).
(c) [2] Compress the polynomial codes with y mod 11. What information did the polynomial code capture that the component sum did not?
''', '''
(a) [2] Both sums are 97+98=195.
(b) [2] "ab": 31*97+98=3105. "ba": 31*98+97=3135.
(c) [2] 3105 mod 11=3; 3135 mod 11=0. Polynomial accumulation incorporates character order; component sum does not. Polynomial hashing can still have collisions for other keys.
''', '11-16')
q(e, 'Separate chaining', 8, '''
An empty table has N=11 and h(k)=k mod 11. Insert distinct keys 12,23,34,8,19,30 using separate chaining; append new entries to their bucket's tail.

(a) [3] Show all nonempty buckets in order.
(b) [2] How many key comparisons does find(34) make when scanning from a bucket's head? What about unsuccessful find(45)?
(c) [2] Delete 23 and show the affected bucket.
(d) [1] Give the load factor before deletion.
''', '''
(a) [3] Bucket 1: [12,23,34]. Bucket 8: [8,19,30]. All others empty.
(b) [2] Three comparisons for 34; three for 45, since 45 mod 11=1 and all three entries must be checked.
(c) [2] Bucket 1 becomes [12,34]; unlink 23 while preserving the remaining chain.
(d) [1] alpha=n/N=6/11. With chaining, load factor may exceed 1 on other instances.
''', '20-26')
q(e, 'Linear probing', 8, '''
An empty table has N=7, h(k)=k mod 7, and probe sequence (h(k)+i) mod 7 for i=0,1,... . Insert 10,17,24,5,12 in that order.

(a) [5] For each insertion list every probed index and its final location.
(b) [1] Give the final array at indices 0..6.
(c) [2] List probes for unsuccessful find(19), including the stopping cell.
''', '''
(a) [5] 10: [3] ->3; 17: [3,4] ->4; 24: [3,4,5] ->5; 5: [5,6] ->6; 12: [5,6,0] ->0.
(b) [1] [12,EMPTY,EMPTY,10,17,24,5].
(c) [2] 19 mod 7=5. Probe 5,6,0,1; index 1 is EMPTY, so stop after four probes. Wraparound is essential.
''', '28-31')
q(e, 'Deletion tombstones', 8, '''
Start with the linear-probing table [12,EMPTY,EMPTY,10,17,24,5], using N=7 and h(k)=k mod 7.

(a) [3] Remove 17, marking its cell AVAILABLE. Trace find(24).
(b) [2] Show why setting that cell to EMPTY would be incorrect.
(c) [3] Insert key 31, which is guaranteed new, reusing the first AVAILABLE cell. Show its probe sequence up to insertion and the final table. If duplicate keys were possible in a map, what extra check would be needed before committing to that tombstone?
''', '''
(a) [3] Index 4 becomes AVAILABLE. find(24) probes 3 (10), 4 (AVAILABLE), 5 (24) and succeeds; tombstones do not terminate a search.
(b) [2] If index 4 were EMPTY, find(24) would incorrectly stop there and report absence despite 24 at index 5.
(c) [3] 31 hashes to 3: probe 3 then 4 and insert at 4. Final [12,EMPTY,EMPTY,10,31,24,5]. With possible duplicate keys, remember the tombstone but continue searching until the existing key, an EMPTY cell, or the probe limit is reached, so put does not create duplicate map entries.
''', '29')
q(e, 'Quadratic probing and double hashing', 6, '''
(a) [3] With N=11 and home index 2, list the first six quadratic-probe indices (2+i^2) mod 11, starting at i=0. Is quadratic probing guaranteed to visit all cells?
(b) [3] For key 24, use h(k)=k mod 11 and d(k)=7-(k mod 7). List the first six double-hash probes (h(k)+i*d(k)) mod 11. Why does a nonzero step smaller than prime N visit every cell eventually?
''', '''
(a) [3] 2,3,6,0,7,5. No: square residues repeat, so some cells are never visited. With prime N and a less-than-half-full table, this scheme does guarantee finding an empty cell.
(b) [3] h(24)=2, d(24)=4. Probes: 2,6,10,3,7,0. A nonzero step modulo a prime is relatively prime to N; repeated additions cycle through all N residues before returning to the start.
''', '32-38')
q(e, 'Expected versus worst-case performance', 6, '''
(a) [2] Under simple uniform hashing, what is the expected chain length for n entries in N buckets, and the expected lookup-time bound?
(b) [2] Give the worst case for chaining and explain why a small load factor alone cannot rule it out.
(c) [2] Explain qualitatively what happens to open-addressing search cost as alpha approaches 1, and why resizing requires rehashing rather than just copying entries into the same indices of a larger table.
''', '''
(a) [2] Expected bucket length alpha=n/N; expected lookup O(1+alpha), assuming constant-time hash evaluation and key comparison.
(b) [2] O(n) if all keys collide in one chain. A low average occupancy does not prevent a poor hash function from concentrating all entries.
(c) [2] Empty cells become scarce and probe sequences lengthen. A changed table size changes compression and probe positions; entries must be placed according to the new hash/probe scheme so future searches can find them.
''', '20-26, 28-40')
q(e, 'Collision probability', 4, '''
Three distinct keys hash independently and uniformly into five buckets.

(a) [2] Compute the probability of no collision.
(b) [2] Compute the probability of at least one collision and explain why this is not the same question as whether one particular pair collides.
''', '''
(a) [2] (5/5)*(4/5)*(3/5)=12/25.
(b) [2] 1-12/25=13/25. A particular pair collides with probability 1/5; "at least one collision" includes collisions involving any of the three pairs, whose events overlap.
''', '24-26')

e = exam('lec14-sorting-part1', 'Lecture 14 - Sorting algorithms, part 1', 'lec14-sorting algorithms - part 1.pdf', 65,
         'Sort in ascending order. Count only key comparisons when requested, not loop-bound tests. A shift moves an existing element one cell right.')
q(e, 'Identify the invariant', 4, '''
Name the algorithm associated with each invariant/step. [1 each]

(a) Insert the next key into a sorted prefix by shifting larger keys.
(b) Select the smallest remaining key and swap it to the start of the unsorted suffix.
(c) Repeated adjacent swaps move the largest remaining key to the right end.
(d) Recursively sort two halves and combine them with a linear merge.
''', '''
(a) Insertion sort. (b) Selection sort. (c) Bubble sort. (d) Merge sort. [1 each]
''', '5-35')
q(e, 'Insertion-sort trace', 6, '''
Run ordinary in-place insertion sort on [8,3,6,2,5], using a strict comparison to shift only keys greater than the saved key.

(a) [4] Show the array after each outer-loop iteration i=1,2,3,4.
(b) [2] Give the number of right shifts during each iteration and their total. Do not count writing the saved key into its final position.
''', '''
(a) [4]
```
i=1: [3,8,6,2,5]
i=2: [3,6,8,2,5]
i=3: [2,3,6,8,5]
i=4: [2,3,5,6,8]
```
(b) [2] Shift counts 1,1,3,2; total 7. The saved key's final write is excluded.
''', '5-11')
q(e, 'Selection-sort trace and counts', 8, '''
Run selection sort on [7,2,5,1,4]. At outer index i, find the minimum of A[i..n-1] and swap it into A[i].

(a) [4] Show the array after i=0,1,2,3.
(b) [2] Count all key comparisons over the whole run.
(c) [2] Count swaps between different indices if self-swaps are skipped. Is the number of comparisons different on already sorted input of the same length?
''', '''
(a) [4] [1,2,5,7,4]; [1,2,5,7,4]; [1,2,4,7,5]; [1,2,4,5,7].
(b) [2] 4+3+2+1=10 comparisons.
(c) [2] Three actual swaps, at i=0,2,3. Comparisons remain 10 for any initial order because each remaining suffix must be scanned completely.
''', '13-18')
q(e, 'Bubble sort and early stopping', 8, '''
Optimized bubble sort scans left to right, shrinks the active suffix by one after each pass, and stops after a pass with no swaps. Start with [1,3,2,4,5].

(a) [4] Show each executed pass, its comparisons and swaps, and the array afterward.
(b) [2] How many comparisons would the naive fixed-pass version make for n=5?
(c) [2] Give tight best- and worst-case time bounds for the optimized version, with example input patterns.
''', '''
(a) [4] Pass 1 compares four adjacent pairs, swaps only 3 and 2, and leaves [1,2,3,4,5]. Pass 2 compares the first three pairs, makes no swaps, and stops. Total comparisons=7, swaps=1.
(b) [2] 4+3+2+1=10, regardless of order.
(c) [2] Best Theta(n) on sorted input (one no-swap pass). Worst Theta(n^2) on reverse-distinct input, requiring quadratic adjacent work.
''', '20-31')
q(e, 'Merge and mergesort trace', 8, '''
(a) [4] Merge L=[2,6,9] and R=[1,3,8,10]. Show the output order and count comparisons between the current left/right keys; do not count copying leftovers.
(b) [4] Sort [7,2,6,1,5,3,8,4] by merge sort. Show all sorted length-2 runs, both sorted length-4 runs, and the final length-8 result.
''', '''
(a) [4] Comparisons: 2 vs 1; 2 vs 3; 6 vs 3; 6 vs 8; 9 vs 8; 9 vs 10. Six comparisons; output [1,2,3,6,8,9,10], with 10 copied after L is exhausted.
(b) [4] Length 2: [2,7], [1,6], [3,5], [4,8]. Length 4: [1,2,6,7], [3,4,5,8]. Final [1,2,3,4,5,6,7,8]. Award 2 for the first level, 1 for the second, 1 for final.
''', '34-55')
q(e, 'Mergesort analysis', 6, '''
Assume n is a power of two and use standard array merge sort that always performs the merge, with one reusable auxiliary array.

(a) [2] Write a recurrence for its running time.
(b) [2] Explain the total work per recursion level and number of levels, and give a tight bound.
(c) [2] Give peak auxiliary storage, distinguishing the merge buffer from the recursion stack. Is this standard implementation in place?
''', '''
(a) [2] T(n)=2T(n/2)+Theta(n), with T(1)=Theta(1).
(b) [2] Each of Theta(log n) merge levels processes Theta(n) entries across all its subproblems. Total Theta(n log n), even on sorted input for the specified implementation.
(c) [2] Buffer Theta(n), recursion stack O(log n), so peak auxiliary space Theta(n). It is not in place. A reusable buffer avoids allocating a fresh full buffer at every recursion level.
''', '34-35, 43-55, 98')
q(e, 'Repair insertion sort', 6, '''
Java evaluates the left operand of && first. This loop can access an invalid array index:
```
temp = A[i];
j = i-1;
while (temp < A[j] && j >= 0) {
    A[j+1] = A[j];
    j--;
}
A[j+1] = temp;
```
(a) [2] Give a two-element input that triggers the problem and explain when it occurs.
(b) [2] Correct the guard.
(c) [2] Why does shifting only strictly larger keys preserve the relative order of equal keys?
''', '''
(a) [2] [2,1] at i=1: shift 2 right, decrement j to -1, then the next test tries to read A[-1] before checking j>=0.
(b) [2] while (j >= 0 && temp < A[j]) checks the bound first and short-circuits safely.
(c) [2] The saved key is placed after equal keys already in the prefix; it never crosses them. Thus earlier equal-key records remain earlier.
''', '10-11')
q(e, 'Choose a sorting method', 4, '''
(a) [2] Choose between insertion sort and selection sort for a small, nearly sorted array; justify in terms of comparisons/shifts.
(b) [2] Choose among insertion, selection, bubble, and merge sort when a worst-case O(n log n) time guarantee is required and linear extra storage is available.
''', '''
(a) [2] Insertion sort benefits from a nearly sorted prefix and few shifts; it can approach linear work. Selection sort still scans every remaining suffix and makes Theta(n^2) comparisons.
(b) [2] Merge sort gives the required O(n log n) worst-case bound. The other three have quadratic worst cases. Its linear merge storage is allowed here.
''', '11, 18, 29-31, 55')

e = exam('lec15-sorting-part2', 'Lecture 15 - Sorting algorithms, part 2', 'lec15-sorting algorithms - part 2.pdf', 70,
         'Sort ascending. For radix sort use stable least-significant-digit passes. Quicksort pivot and partition rules are specified per question.')
q(e, 'Quicksort partition with equal keys', 4, '''
Partition [4,2,4,1,3,4] using pivot value 4 into less-than L, equal E, and greater-than G, preserving encounter order within each group.

(a) [2] Give L,E,G.
(b) [2] Which groups are recursively sorted? Why is excluding E useful when many keys equal the pivot?
''', '''
(a) [2] L=[2,1,3], E=[4,4,4], G=[].
(b) [2] Recurse only on L and G. E is already correct relative to both groups, and excluding all equal keys prevents repeatedly repartitioning them. An all-equal array is finished in one linear three-way partition.
''', '5-6')
q(e, 'In-place partition trace', 6, '''
Use A=[8,3,7,1,6,2,5], with last element 5 as pivot. Set l=0,r=5. Advance l while l<=r and A[l]<5. Decrease r while l<=r and A[r]>=5. If l<r, swap A[l],A[r], then increment l and decrement r. Repeat until crossed; finally swap A[l] with the pivot at index 6.

(a) [4] Show every swap and the final array.
(b) [2] Give the returned pivot index and the two subarray index ranges to sort recursively.
''', '''
(a) [4] Swap indices 0,5 -> [2,3,7,1,6,8,5]. Next scan stops at l=2,r=3; swap -> [2,3,1,7,6,8,5]. Now l=3,r=2. Final pivot swap (3,6) -> [2,3,1,5,6,8,7].
(b) [2] Pivot index=3. Recurse on indices 0..2 and 4..6; do not include the placed pivot. Partitioning does not fully sort either side.
''', '7-9')
q(e, 'Quicksort time and stack', 8, '''
Assume distinct keys and ordinary two-way recursive quicksort.

(a) [3] With the last element always the pivot, analyse sorted input: give subproblem sizes, a recurrence, and a tight time bound.
(b) [2] Give the time bound when splits are always roughly 1/4 and 3/4; explain why unequal splits can still be efficient.
(c) [2] Does choosing a random pivot guarantee O(n log n) worst-case time? State the expected bound and the worst case.
(d) [1] Give recursion-stack space for balanced splits and maximally unbalanced splits, without tail-recursion optimization.
''', '''
(a) [3] Sizes n-1 and 0; T(n)=T(n-1)+Theta(n). Summing n+(n-1)+...+1 gives Theta(n^2).
(b) [2] Theta(n log n). Along even the larger branch, size shrinks by a fixed factor 3/4, giving logarithmic depth and linear total partition work per level.
(c) [2] Randomization gives expected O(n log n), not a worst-case guarantee. A sequence of unlucky extreme pivots still gives Theta(n^2).
(d) [1] O(log n) balanced; O(n) worst case. In-place partitioning does not eliminate the recursive call stack.
''', '21-25')
q(e, 'Comparison lower bound', 8, '''
(a) [4] Explain why a deterministic comparison sort on n distinct keys needs a decision tree with at least n! leaves and height at least log(n!).
(b) [2] Show log(n!) is Omega(n log n), for example by considering the largest n/2 factors for even n.
(c) [2] Why does an O(n+N) integer bucket sort not contradict this lower bound?
''', '''
(a) [4] There are n! possible relative input orders, each requiring the correct ordering of the distinct records. A correct comparison decision tree needs at least one leaf per possibility. Binary comparisons create at most 2^h leaves at height h, so 2^h>=n! and h>=log(n!).
(b) [2] For even n, n! >= (n/2)^(n/2). Taking logs gives log(n!) >= (n/2)*log(n/2)=Omega(n log n).
(c) [2] Bucket sort uses bounded integer keys as array indices, gaining information through operations outside the comparison-only model. Its cost also depends on the key-range size N.
''', '26, 28-32')
q(e, 'Stable buckets and key ranges', 8, '''
Records have (key,label): [(2,A),(0,B),(2,C),(1,D),(0,E)]. Keys lie in 0..2.

(a) [3] Show the FIFO buckets and the resulting sorted record sequence.
(b) [2] Explain what goes wrong with stability if entries are inserted at each bucket's front and later removed from its front.
(c) [3] Give time and space bounds for n records and N possible keys using the lecture's bucket-of-sequences method. What indexing change handles integer keys in [-5,5]?
''', '''
(a) [3] B0=[(0,B),(0,E)], B1=[(1,D)], B2=[(2,A),(2,C)]. Output [(0,B),(0,E),(1,D),(2,A),(2,C)].
(b) [2] LIFO handling reverses equal-key records within a bucket, violating their original relative order.
(c) [3] Time O(n+N); extra storage O(n+N) for bucket headers and record references in this method. For [-5,5], use 11 buckets and index k-(-5)=k+5.
''', '28-36')
q(e, 'Decimal radix trace', 6, '''
Use stable LSD radix sort on [329,457,657,839,436,720,355], treating every number as exactly three decimal digits.

(a) [3] Give the sequence after each of the units, tens, and hundreds passes.
(b) [2] Explain why stability in the tens pass matters to the ordering established by the units pass.
(c) [1] Give the running time for n numbers of d digits in base b.
''', '''
(a) [3] Units: [720,355,436,457,657,329,839].
Tens: [720,329,436,839,355,457,657].
Hundreds: [329,355,436,457,657,720,839].
(b) [2] Within equal tens digits, stability retains the units order, producing sorted two-digit suffixes. Each later pass must retain the order established for less significant digits.
(c) [1] O(d(n+b)); linear in n when both d and b are fixed constants.
''', '38-46')
q(e, 'Lexicographic stable passes', 6, '''
Sort tuples [(2,1,A),(1,2,B),(2,0,C),(1,1,D)] by the first two numeric coordinates; the letter is a record label, not part of the key.

(a) [3] Give the result after a stable second-coordinate pass and then after a stable first-coordinate pass.
(b) [2] Explain why sorting the whole sequence by first coordinate and then by second coordinate would not generally give the required order.
(c) [1] Which comparison sorts from the lectures can be stable with their standard careful implementations: insertion, selection by swapping, merge, or in-place quicksort?
''', '''
(a) [3] Second-coordinate pass: [(2,0,C),(2,1,A),(1,1,D),(1,2,B)]. First-coordinate pass: [(1,1,D),(1,2,B),(2,0,C),(2,1,A)].
(b) [2] The last global stable sort becomes the primary ordering. Sorting second coordinate last would group by second coordinate even across different first coordinates. Least-significant coordinate must be processed first.
(c) [1] Insertion sort and merge sort (take the left item first on equal keys). Standard selection swapping and in-place quicksort are not stable.
''', '33-40')
q(e, 'Select an algorithm under constraints', 4, '''
(a) [2] You need stable sorting of arbitrary comparable records with O(n log n) worst-case time and may allocate O(n) storage. Choose an algorithm and specify its equality rule.
(b) [2] You have n nonnegative fixed-width 32-bit integers. Explain how bitwise radix sort can take O(n), and state the dependence that must be restored if the bit width grows with n.
''', '''
(a) [2] Merge sort; when the next keys are equal, take the left-run record first to preserve original order.
(b) [2] Perform 32 stable binary-bucket passes, each O(n+2), giving O(32n)=O(n). For variable width w, restore the factor: O(w(n+2)), normally written O(wn).
''', '25, 36, 41-45')

e = exam('wrap-up-cumulative', 'Wrap-up - Cumulative practice final', 'wrap-up.pdf', 120,
         'Use zero-based arrays, edge-count tree height, and AVL BF = right height - left height. For (2,4) splits promote the third of four keys. Use alphabetical graph ties. All questions are independent.')
q(e, 'Analysis and amortization', 10, '''
(a) [4] Give the exact tick count and a tight running-time bound for n=2^k:
```
i = 1
while i <= n:
    for j = 1 to i: tick()
    i = 2*i
```
(b) [3] Prove 4n^2+3n is Theta(n^2) using explicit constants.
(c) [3] State the worst-case time for one array-list append under doubling, and the amortized cost over m appends from empty. Justify with the copying sum.
''', '''
(a) [4] 1+2+...+2^k=2n-1 ticks; Theta(n) time. Charging each outer iteration as n would give a loose bound.
(b) [3] For n>=1, 4n^2 <= 4n^2+3n <= 7n^2; c0=4,c1=7,n0=1.
(c) [3] One append can cost O(n) at a resize. Across m appends, copied capacities form 1+2+4+...<2m, so total O(m) and amortized O(1).
''', '4-5, 27; details in lecture 01 and lecture 03')
q(e, 'Lists, stacks, and queues', 10, '''
(a) [4] Start with empty stack S and queue Q. Execute S.push(1), S.push(2), Q.enqueue(S.pop()), S.push(3), Q.enqueue(S.pop()), S.push(Q.dequeue()). Give final S bottom-to-top and Q front-to-back.
(b) [3] Write constant-time remove(p) link updates for a valid data node in a doubly linked list with sentinels, including a size update and returned element.
(c) [3] Compare atIndex(i) and indexOf(p) in an array sequence with stored ranks versus a linked sequence. Explain why known position does not necessarily mean known index.
''', '''
(a) [4] After the first pop, Q=[2], S=[1]. After pushing/popping 3, Q=[2,3], S=[1]. Final S=[1,2], Q=[3].
(b) [3] Save x=p.element; set p.prev.next=p.next and p.next.prev=p.prev; decrement size; invalidate p and return x. No search is needed because p is already supplied.
(c) [3] Array: both O(1) when ranks are maintained. Linked: both O(n) worst case due to traversal. A node reference gives identity/location, but its rank can change when earlier nodes are inserted or removed.
''', '4-7')
q(e, 'Trees and traversals', 10, '''
A binary tree has root K; left child D with children B,F; right child P with left child M and no right child. B,F,M are leaves.

(a) [4] Give preorder, inorder, postorder, and breadth-first order.
(b) [3] Give height, number of edges, and whether the tree is full and/or complete. Justify.
(c) [3] A different full binary tree has 21 nodes. Give its internal-node and leaf counts, and explain the equation used.
''', '''
(a) [4] Pre: K,D,B,F,P,M. In: B,D,F,K,M,P. Post: B,F,D,M,P,K. Breadth-first: K,D,P,B,F,M.
(b) [3] Height 2, edges 5. Not full, since P has one child. Complete, since the last-level nodes occupy the leftmost three positions with no gaps.
(c) [3] I=10,L=11. For a full tree L=I+1 and I+L=21, so 2I+1=21.
''', '8-9, 28')
q(e, 'Heaps and sorting', 10, '''
(a) [4] Insert 1 into min-heap [2,6,4,9,8,7], showing every swap.
(b) [3] Starting independently from [2,6,4,9,8,7], perform removeMin and give the final heap.
(c) [3] Explain the separate costs of bottom-up heap construction and all removals in heapsort; give overall time and auxiliary space for the in-place iterative implementation.
''', '''
(a) [4] Append [2,6,4,9,8,7,1]; swap indices 6,2 -> [2,6,1,9,8,7,4]; swap 2,0 -> [1,6,2,9,8,7,4].
(b) [3] Return 2; replace root by 7 -> [7,6,4,9,8]; swap root with 4 -> [4,6,7,9,8].
(c) [3] Build O(n), repeated removals O(n log n), overall O(n log n). Iterative in-place heapsort uses O(1) auxiliary space.
''', '10-12, 33')
q(e, 'Maps and AVL trees', 10, '''
(a) [2] A map contains (cat,2). What should put(cat,9) do to the value and the number of entries?
(b) [4] Start with an empty AVL tree and insert 30,10,20,40,50. Show the tree after the first repair and the final tree; name both rotation cases.
(c) [2] Compare worst-case search in an arbitrary BST and an AVL tree.
(d) [2] Why can AVL deletion require multiple restructurings while insertion needs only one restructuring site?
''', '''
(a) [2] Replace the value by 9; the entry count is unchanged because map keys are unique.
(b) [4] Inserting 20 causes LR at 30: root 20 with children 10,30. Insert 40 as right child of 30. Insert 50 causes RR at 30: final root 20, left 10, right 40 with children 30,50.
(c) [2] Arbitrary BST O(n) worst case if it becomes a chain; AVL O(log n) because its height is bounded logarithmically.
(d) [2] Insertion repair restores the previous subtree height. Deletion repair can reduce subtree height, making higher ancestors newly imbalanced.
''', '13-16')
q(e, '(2,4) trees and hashing', 10, '''
(a) [4] A (2,4) tree has root [20] with children [5,10,15] and [30]. Insert 12, promoting the third key of the overflowing child. Give the final tree.
(b) [2] In a (2,4) deletion, what determines whether transfer or fusion is used?
(c) [3] Insert 8,15,22,3 into an empty linear-probing table of capacity 7 with h(k)=k mod 7. Give the final table, then replace the entry for 15 by the correct deletion marker.
(d) [1] Why must a search continue past that marker?
''', '''
(a) [4] Child becomes [5,10,12,15]; promote 12. Final root [12,20], children [5,10], [15], [30].
(b) [2] Transfer if an adjacent sibling has at least two keys and can donate; otherwise fuse with an adjacent one-key sibling and a parent separator, possibly propagating underflow.
(c) [3] Before deletion: [EMPTY,8,15,22,3,EMPTY,EMPTY]. After: [EMPTY,8,AVAILABLE,22,3,EMPTY,EMPTY].
(d) [1] Colliding entries may lie farther along the probe sequence; EMPTY would incorrectly terminate a lookup for 22.
''', '17-23')
q(e, 'Graph representation and traversals', 10, '''
Use undirected vertices A,B,C,D,E and edges AB,AC,BD,CD,DE. Process neighbours alphabetically.

(a) [3] Give adjacency lists and the degree sum.
(b) [3] Give recursive DFS discovery order from A and its discovery edges.
(c) [2] Give BFS order and a minimum-edge path from A to E.
(d) [2] Give traversal time for adjacency lists versus a matrix.
''', '''
(a) [3] A:B,C; B:A,D; C:A,D; D:B,C,E; E:D. Degrees 2,2,2,3,1 sum to 10=2m.
(b) [3] DFS: A,B,D,C,E. Discovery edges AB,BD,DC,DE. AC is the non-tree back edge.
(c) [2] BFS: A,B,C,D,E. Parent path A,B,D,E has 3 edges, minimum possible; A,C,D,E is another equally short path.
(d) [2] O(n+m) with adjacency lists, O(n^2) with a matrix scanning each row.
''', '24-25, 29')
q(e, 'Dijkstra versus Prim', 10, '''
Use the undirected triangle AB=2, AC=3, BC=2. Start both algorithms at A.

(a) [4] Give Dijkstra's extraction order, final distance labels, and parent edges.
(b) [3] Give Prim's extraction order, selected edges, and total tree weight.
(c) [3] Explain precisely why their update for C differs when B is processed. Is Dijkstra's resulting tree necessarily an MST?
''', '''
(a) [4] Order A,B,C; distances A=0,B=2,C=3; parent edges AB,AC. Via B, the candidate distance to C is 4, so C's label 3 is unchanged.
(b) [3] Order A,B,C; edges AB,BC; total weight 4. B improves Prim's key(C) from 3 to 2.
(c) [3] Dijkstra compares total distance 2+2=4; Prim compares only connecting edge weight 2. Dijkstra's tree has weight 5 here and is not an MST; it optimizes source distances.
''', '30-31')
q(e, 'Kruskal and correctness', 10, '''
Use undirected edges AB=1, BC=2, AC=3, CD=4, BD=5 on vertices A,B,C,D.

(a) [4] Trace Kruskal until the MST is complete, including any rejected edge, and give total weight.
(b) [3] Explain the rejection using clusters and a cycle.
(c) [3] Give an exchange argument that the lightest edge across a cut belongs to some MST; be careful about equal weights.
''', '''
(a) [4] Accept AB=1; accept BC=2; reject AC=3; accept CD=4; stop. MST weight=7.
(b) [3] After AB and BC, cluster {A,B,C} already connects A to C; AC closes cycle A-B-C-A. D remains separate until CD is accepted.
(c) [3] Add minimum crossing edge e to an MST that lacks it; its new cycle contains another crossing edge f. Remove f. Since w(e)<=w(f), the new spanning tree costs no more and is also an MST. Ties guarantee membership in some MST, not necessarily every MST.
''', '31-32; proof details in lecture 12, pp. 30-35')
q(e, 'Sorting, stability, and algorithm choice', 10, '''
(a) [3] Use stable two-pass decimal LSD radix sort on [42,13,31,22,11]. Show both passes.
(b) [3] Give tight worst-case time bounds for insertion sort, merge sort, and ordinary two-way quicksort; state which can guarantee stability in the lecture implementations.
(c) [2] What is the comparison-sorting worst-case lower bound, and why can radix sort beat it for fixed-width integers?
(d) [2] Choose a sort for a small nearly sorted array, then for arbitrary records requiring stability and a worst-case O(n log n) guarantee.
''', '''
(a) [3] Units: [31,11,42,22,13]. Tens: [11,13,22,31,42]. Equal digit groups must preserve the previous pass's order.
(b) [3] Insertion Theta(n^2), stable with strict shifts. Merge Theta(n log n), stable by choosing left on equal keys. Ordinary two-way quicksort Theta(n^2) worst case; standard in-place partition is not stable.
(c) [2] Omega(n log n) comparisons in the worst case. Radix sort uses digit values as bucket indices and fixed-width assumptions, so it is not limited to comparison-only information.
(d) [2] Insertion sort for the small nearly sorted array; stable merge sort for the guaranteed-bound requirement.
''', '33-34; details in lectures 14-15')
