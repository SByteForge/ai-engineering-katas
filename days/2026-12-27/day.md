# Day 2026-12-27 · Item 3 of 91

Topics so far: AI vs ML vs DL vs LLMs · training vs inference · next-token prediction (first look) · Python variables and types

---

## 1. Fundamental concept
A model was trained on last year's customer data. This year its answers keep getting worse, and nobody has tampered with it.

- Is this **data poisoning** or **drift**? Why?
- For each of the two problems, does it start at **training** time or at **inference** time?

**My answer:**

> this seems most probably of data drift as nobody has tempered but could data poinsioning as well. the answer is incomplete without input why because if this pass certain cases only then this could be data posioning if this overll perfoming bad after arrival of new data thenv it could be dta drift.
>
> data posioning start at training period and data drift will occure in inferecne

**Feedback · Score: 3/4**

What was right:
- Drift is the right call, and "nobody tampered" is the right reason.
- Good instinct: failing only on certain inputs points to poisoning (a hidden trigger), while getting worse overall as new data arrives points to drift.
- Poisoning enters at training time, and drift shows up at inference time. Both correct.

What was missing:
- Commit to an answer. The question already rules poisoning out, because poisoning needs someone to deliberately corrupt the data. In an interview, say "drift" first, then add the caveat.
- Say *why* drift happens: the model's weights are frozen after training, but the world keeps changing, so this year's inputs no longer look like last year's training data.
- Name the two kinds: **data drift** (the inputs change, e.g. new products, new slang) and **concept drift** (the right answer for the same input changes, e.g. a new refund policy).

Model answer:
> This is **drift**, not poisoning. Poisoning is an attack: someone deliberately puts bad examples into the training data, usually to plant a hidden trigger, so the model fails on specific inputs. Here nobody tampered, and quality is falling across the board. That is the classic sign of drift: the model learned last year's patterns and its weights are frozen, but this year's customers ask different things (data drift) or the correct answers have changed (concept drift).
> **Poisoning** enters at **training** time, because the bad data goes into the weights. (In RAG systems, a poisoned document can also strike at inference time; we'll cover that later.)
> **Drift** is *caused* by a gap between training data and real-world data, but it *shows up* at **inference** time, as worse live answers. The fix is to monitor live quality and retrain or refresh the model with recent data.


---

## 2. Python (predict the output)
What does this print, line by line? Run it afterwards with `uv run days/2026-12-27/q2_python.py`.

```python
tokens = 1200
price_per_1k = 0.5
cost = tokens / 1000 * price_per_1k
flagged = False

print(type(tokens), type(cost))
print(f"Cost: {cost} USD, flagged: {not flagged}")
```

**My predicted output:**
```
class int, class < float>
Cost: .6 USD flagged: fales
```

**Feedback · Score: 2/4**

Actual output:
```
<class 'int'> <class 'float'>
Cost: 0.6 USD, flagged: True
```

What was right:
- The types: `1200` is an `int`, and dividing with `/` always gives a `float`.
- The cost value: 1200 / 1000 = 1.2, and 1.2 × 0.5 = 0.6.

What was missing:
- `not flagged` is `not False`, which is **`True`**. An f-string evaluates whatever is inside `{ }` before printing it, so it prints the result of the `not`, not the variable's stored value.
- In predict-the-output questions the exact text counts: Python prints `0.6` (not `.6`), keeps the comma that is in the string (`USD, flagged`), and prints a type as `<class 'int'>`.

Model answer:
```
<class 'int'> <class 'float'>
Cost: 0.6 USD, flagged: True
```


---

## 3. DSA
You get a list of access decisions from a log. Return a dict that counts how many times each decision appears.

Input:
```python
["allow", "deny", "allow", "allow", "deny"]
```
Output:
```python
{"allow": 3, "deny": 2}
```

**My solution (first attempt, sent in chat):**
```python
final_decision={}
for i in decision:
if i.key in final_decision:
final_decision[i.key]+=1
else:
final_decision[key]=i.key
```

**Feedback · Score: 2/4**

What was right:
- The approach is exactly right: an empty dict, a loop over the list, "if seen before, add 1, otherwise add it". That is the standard counting pattern.

What was missing:
1. **No indentation.** Python uses indentation to know what is inside the `for`, the `if` and the `else`. Without it, the code won't run.
2. **`decision` vs `decisions`.** The function's input is called `decisions`.
3. **`i.key` doesn't exist.** Each `i` is already a plain string like `"allow"`, so `i` itself is the key.
4. **The `else` branch** uses `key`, which was never defined, and stores the word instead of the count. The first time you see a decision, its count should be `1`.
5. **No `return`.** Without one, the function gives back `None`, which is why the check prints FAIL.

Model answer:
```python
def count_decisions(decisions):
    counts = {}                      # decision -> how many times seen
    for decision in decisions:       # each item is a string, e.g. "allow"
        if decision in counts:       # seen it before?
            counts[decision] += 1    # yes: add one
        else:
            counts[decision] = 1     # first time: start at 1
    return counts                    # hand the result back to the caller
```
- **Time:** O(n): one pass over the list, and each dict lookup is O(1) on average.
- **Space:** O(k): one dict entry per *distinct* decision (here k = 2).
- Shorter versions you'll see later: `counts[d] = counts.get(d, 0) + 1`, or `collections.Counter(decisions)`.

Done: the fixed `q3_dsa.py` prints PASS.


---

## 4. System design
A pharma company wants an internal assistant that answers employees' questions about HR policies. You have an AWS account with Amazon Bedrock.

- Would you train your own model, or use an existing LLM? Justify it in 2 to 3 lines.
- In this system, which part is training and which part is inference?
- Name one security risk, and say how you'd reduce it.

**My answer:**


**Feedback · Score: /4**


---

## Total: /16
