# Exercise · Review the pilot with finance

Copy the [review template](templates/review.md) to your work folder.

1. Run the replay. Before reading each answer, write down what the assistant could establish from its observations.
2. Look at the tests for the booking cutoff. Keep the stay fixed, change the nightly rate to €170 and predict the result for both dates.
3. Inspect the report access test. Explain why an unknown report and a colleague's report return the same message.
4. Propose a change that handles the dispute while still answering a question about today's rate without opening a personal expense report.

<details><summary>Compare your reasoning</summary>

A €170 room meets both limits. A €185 room separates the two policies. The expense service should restrict each read to the signed-in employee. For a general policy question, reading that employee's spending history would be unnecessary.

</details>
