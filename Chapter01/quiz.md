# Chapter 1 quiz

Try each question before opening its answer note.

**1. What makes an FDE engagement different from a consulting engagement?**
<details><summary>Answer note</summary>A few people who each advise, define the product, build and deploy, instead of a large team of specialists billed by the hour. Pricing tied to the customer's measured outcome. The work ends with a handover the customer's team can own.</details>

**2. What does "confidently failing" mean, and what is the defense?**
<details><summary>Answer note</summary>The system works on the few cases its builder tried and fails quietly on the rest, while looking finished. The defense is a large written test set (30-40 cases, not 2-3), run on every change, with traces so failures can be located.</details>

**3. Match each hat to its lens and question.**
<details><summary>Answer note</summary>Product manager: customer lens, what job is the user trying to complete? AI engineer: system lens, what must work beyond the model call? Software engineer: delivery lens, what is the smallest useful change we can validate?</details>

**4. The widget passes all technical tests but support tickets don't fall. Why is replacing the model usually the wrong first move?**
<details><summary>Answer note</summary>The tests prove technical behavior, not understanding. The cause may be inconsistent terminology, missing glossary terms, untested pages or something outside the AI component. Investigate with tickets and bilingual review, write a hypothesis, and test it. A glossary and consistency checks may fix it with the same model.</details>

**5. Sort these: (a) "Most support questions come from a few pages." (b) "The localization team approves legal terminology." (c) "Glossary-aware translation will reduce terminology confusion."**
<details><summary>Answer note</summary>(a) assumption, not yet verified. (b) confirmed fact. (c) engineering hypothesis, testable.</details>

**6. Why shouldn't you set a 99.9% target during discovery?**
<details><summary>Answer note</summary>There's no traffic or business data to justify it yet. Write the requirement with the threshold open and name who will set it, from what data.</details>

**7. Name the three validation levels and what each proves.**
<details><summary>Answer note</summary>Technical: it behaves as specified. User: the target audience can understand and use it. Business: the intended outcome moved. Passing one proves nothing about the others.</details>

**8. A security reviewer is blocking your data access. What do you bring to the next conversation?**
<details><summary>Answer note</summary>Start from their constraint: an architecture with minimal data exposure and a clear audit trail, and one specific ask with a date ("approve read access to the policy store by Friday"), not a request for general support.</details>
