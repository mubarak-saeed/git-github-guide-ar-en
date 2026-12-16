# Lesson 85: GitHub Classroom

[النسخة العربية](../../ar/github/85-github-classroom.md)

## What it is

GitHub Classroom helps teachers run coursework on GitHub. A classroom belongs to an organization; each **assignment** gives every student (or group) their own repository created from starter code, optionally with **autograding** tests that run on each push. Teachers track progress from a dashboard, leave feedback through pull requests, and can connect a roster or learning management system.

## Why you need it

- Give every student an identical, ready-to-code repository in one click.
- Grade automatically with tests, while still reviewing real Git history.
- Teach the actual GitHub workflow students will use at work.

## Practical Example

1. Create a classroom linked to your organization and add students through the roster or an invite link.
2. Create an assignment: choose individual or group work, set a deadline, and pick a template repository as starter code.
3. Add autograding tests that run on push, with points per test if you want a score.
4. Share the assignment invitation link; each student accepts and receives their own repository.
5. Follow submissions in the classroom dashboard, open a student's repository, and give feedback in the feedback pull request.

## Commands and UI Steps

UI steps: `classroom.github.com → New classroom → organization → New assignment → starter code + autograding + deadline → invitation link`. Students then work normally:

```bash
git clone https://github.com/OWNER/assignment-USERNAME.git
# edit, commit, push — autograding runs on each push
```

## Try it on GitHub

Start at [classroom.github.com](https://classroom.github.com/). You need an organization you administer; create a free test organization first if you do not have one.

## Common Mistakes

| Mistake | Cause and fix |
|---|---|
| Using one shared repository for all students | Students overwrite and copy each other. Assignments create one repository per student or group. |
| Autograding tests students can edit to pass | Keep the real tests protected or outside the student repository, and treat visible tests as guidance. |
| No deadline or late policy in the assignment | Set both in Classroom so timestamps, not arguments, decide lateness. |

## Exercise

Create a test classroom with one individual assignment from a template repository, accept it with a second account if possible, push a commit, and confirm autograding reports a result.

## Official References

- [GitHub Docs: About GitHub Classroom](https://docs.github.com/en/education/manage-coursework-with-github-classroom/get-started-with-github-classroom/about-github-classroom)
- [GitHub Docs: Create an individual assignment](https://docs.github.com/en/education/manage-coursework-with-github-classroom/teach-with-github-classroom/create-an-individual-assignment)

---

[⬅ Previous: Enterprise Managed Users](84-enterprise-managed-users.md) · [Index](README.md) · [Next: GitHub Path Index ➡](README.md)
