# Python Task Manager

A command-line task manager for a small team. Users can assign tasks, track deadlines, and update their own work. The admin menu adds user registration, deletion, and reports on completion and overdue work.

## Try it locally

You need Python 3 and no external packages. From the repository folder, create a local demo login and run the program:

```sh
printf 'admin, local-demo-only\n' > user.txt
python3 task_manager.py
```

Use `admin` as the username and `local-demo-only` as the password. Run the setup command once in a fresh copy, since it replaces any existing `user.txt`.

1. Choose **a** to assign a task to `admin`.
2. Choose **vm** to see your tasks and update or complete one.
3. Choose **gr** to generate task and user statistics.
4. Choose **e** to exit.

## Storage and scope

The app stores users and tasks in local text files and writes two reports. For this command-line learning project, the login file stores demo passwords in plain text. Use fictional users and unique throwaway values.

Built as a HyperionDev bootcamp capstone.
