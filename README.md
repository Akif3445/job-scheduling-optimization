# Job Scheduling Optimization

Minimizing total tardiness cost in job scheduling using random generation, crossover and mutation operations.

## What it does

There are 11 jobs, each with a completion time, deadline and penalty cost. The program tries to find the best order to process these jobs so that the total tardiness penalty is as low as possible.

## How it works

1. Generates 4 random job orderings and picks the 2 best ones
2. Applies crossover on these 2 to create 2 new orderings
3. Picks the best among all 4 and applies a random swap mutation
4. Prints the final ordering with its total cost

## Run

```bash
python job_scheduling_optimization.py
```

## Example Output

```
Is | Tamamlanma | Termin | Ceza
-----------------------------------
  A  |     4      |   5    |  10
  B  |     3      |   6    |  15
  ...
Opsiyon 1: ['B', 'A', 'G', ...]  -->  toplam maliyet= 285
...
En dusuk maliyet: 270
```
