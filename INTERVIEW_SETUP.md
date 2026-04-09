# Running The Test

A Codespace must be created before the interview, and the link shared with the candidate at
the start of the interview.

The candidate has been told in advance that they will need a GitHub account and will be doing the test
in Codespaces.

The candidate will have the hour slot to complete the test. This includes introductions and set-up.

The interview team should run the ensure_env.py script in the terminal window in Codespaces
to ensure the environment is configured correctly.

The following steps must be followed to run the test.

## Codespace - Set up 15 - 30 mins before interview

- At least 15-30 mins before the interview, open the repository on GitHub and check the main branch is blank with no spurious commits.
- Click 'Use this template' on the main branch in this repo.
- Ensure that 'Include all branches' is set to 'Off' (we don't want to copy the `solutions` branch.
- Give it an innocuous name (random string etc.) so that people trawling the GitHub Org can't randomly stumble across it.
- Make the repo visibility public and click 'Create repository'
- Double check that the copied repo only has 1 branch (main) and that the solutions branch has not also been copied.
- Click the Green 'Code' button, and create a Codespace on main.
- Wait for the Codespace to open, and give it a few minutes to spin up.
- An automated script should run after 2 or 3 minutes which runs `pip install -r requirements.txt` automatically, and installs all the packages for the candidate.
- If this doesn't run after 5 minutes, you can run `pip install -r requirements.txt` yourself to install the packages.
- Once the Codespace is open, run `python ensure_env.py` in the terminal and make sure it completes without errors.
- Click 'Liveshare' on the bottom left to enable live sharing (see screenshot 1 below).
- This will copy a Codespace link to your clipboard.
- Share this link to the other panel member to ensure they can open it.
- The 2nd panel member can either open VS Code in the brower, or locally (depending on preference).
- You will need to ensure that the other panel member has read/write access to the terminal so that they can run commands.
- The 2nd panel member should get a prompt to request read/write access. If they click this, then the panel chair will be prompted to approve read/write access.
- Ensure the other panel member can run `python ensure_env.py` without error.
- You can also edit permissions to the terminal in the VS Code extension, ensuring that other users have read/write access (see screenshot 2 below).

Screenshot 1
<img width="1742" height="977" alt="image" src="https://github.com/user-attachments/assets/f49eb0f9-dc46-425a-b414-7686ea3a7597" />

Screenshot 2
<img width="1698" height="861" alt="image" src="https://github.com/user-attachments/assets/75233380-ff20-4b29-bc0f-c74987592c3a" />


## Test

- Once the Codespaces is working and has been set-up with the 2nd panelist, join the interview with the candidate.
- Say they're here for the 1 hour tech test, briefly introduce yourself and the other panel member.
- Say the test will be run in Codepsaces (they should know this in advance).
- Share your screen showing your Codespaces instance and give the candidate a short tour of the repository.
- Show them the `test_tasks.py` file where they can find the questions they will be working through.
- Show them the data folder - explain that the csv file is there to be used in the test, and the json file can be used on question 3 if needed.
- Ensure you explain to the candidate to attempt all questions, and to move on if they get stuck. The Candidate can also ask the panel for assistance if needed but should try to work alone.
- Explain how they can run any python file they create themselves via the terminal.
- Let the candidate know that if we experience technical issues relating to Codespaces, we can pause their time and add it to the end. If technical issues are particularly disruptive, we may reschedule the test for a later date.
- Let the candidate know they cannot use AI for this test but can use Google if they need to.
- Ask candidate if they have any questions.
- Stop sharing your screen and ask the candidate to share their screen (so you can see them work in Codespace).
- Share the Codespaces link with the candidate.
- When they click the link, make sure they sign-in using GitHub (we do not want them to join anonymously).
- Once they have access, ask the candidate to run `pwd` to make sure they can run commands on the terminal.
- The candidate may get a prompt to request read/write access. Ask them to request read/write access, and accept the request on your Codespaces instance.
- You can also update read/write permissions in your own Codespaces instance, using the steps shown in Screenshot 2 above.
- Ensure the person who created the Codespace keeps it focused in a tab (its been known to lag when not focused, don't switch tabs!).

## During the Test

- The candidate will have until the end of the hour to finish the test (you may also need to add on 5 or 10 minutes if you experienced any technical difficulties).
- Ensure the person who created the Codespace keeps it focused in a tab (its been known to lag when not focused, don't switch tabs!).
- If the candidate is really stuck, you can ask them to try to explain their thinking to help them along.
- Give the candidate a warning when they have 15 minutes remaining of the test to ensure that they try to complete all questions.
- If the candidate is really stuck, the panel can run commands in the terminal if needed (i.e, to help them check out a branch).
- The panel can also paste some of the code from the `solutions` branch to help candidates move through the test if needed.
- The panel should be recording notes throughout the test to help them score the candidate.

## Ending the Test

- Ask the candidate to use git to add their changed files, and commit them to their branch
- Ask them to close the Codespace instance.
- Thank the candidate for attending, and let them know we will be in touch with them in the next few weeks to let them know the outcome
- Set the copied repo to private
