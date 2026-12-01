#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <fcntl.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <signal.h>
#include <stdbool.h>

#define MAX_LINE_LEN 2048
#define MAX_ARGS 512

// Foreground and background process variables
int last_fg_status = 0;
int fg_terminated_by_signal = 0;
int foreground_only_mode = 0;
pid_t background_pids[MAX_ARGS];
int bg_count = 0;


/* Requirement 7: Signal Handlers */

// Custom handler for SIGTSTP
void handle_SIGTSTP(int sig) {
    if (foreground_only_mode == 0) {
        char* msg = "\nEntering foreground-only mode (& is now ignored)\n: ";
        write(STDOUT_FILENO, msg, strlen(msg));
        foreground_only_mode = 1;
    } else {
        char* msg = "\nExiting foreground-only mode\n: ";
        write(STDOUT_FILENO, msg, strlen(msg));
        foreground_only_mode = 0;
    }
}

// Helper to track and clean background processes
void check_background_processes() {
    int child_status;
    pid_t spawnPid;

    for (int i = 0; i < bg_count; i++) {
        if (background_pids[i] > 0) {
            spawnPid = waitpid(background_pids[i], &child_status, WNOHANG);
            if (spawnPid > 0) {
                if (WIFEXITED(child_status)) {
                    printf("background pid %d is done: exit value %d\n", spawnPid, WEXITSTATUS(child_status));
                    fflush(stdout);
                } else if (WIFSIGNALED(child_status)) {
                    printf("background pid %d is done: terminated by signal %d\n", spawnPid, WTERMSIG(child_status));
                    fflush(stdout);
                }
                background_pids[i] = 0;
            }
        }
    }
}


int main() {
    // Change the disposition of SIGINT and SIGTSTP
    signal(SIGINT, SIG_IGN);
    signal(SIGTSTP, handle_SIGTSTP);

    char *line = NULL;
    size_t len = 0;
    char *args[MAX_ARGS];

    while (true) {
        check_background_processes();


        /* Requirement 1: Provide a prompt for running commands */

        printf(": ");
        fflush(stdout);

        // Read stdin, append null character
        if (getline(&line, &len, stdin) != -1) {
            size_t actual_length = strlen(line);
            if (actual_length > 0 && line[actual_length - 1] == '\n') {
                line[actual_length - 1] = '\0';
            }
        }


        /* Requirement 2: Handle blank lines and comments */

        // Ignore comment lines
        if (strlen(line) == 0 || line[0] == '#') {
            continue;
        }

        // Tokenize arguments, store in args[] array
        int arg_count = 0;
        char *token = strtok(line, " ");
        while (token != NULL && arg_count < MAX_ARGS) {
            args[arg_count] = token;
            arg_count++;
            token = strtok(NULL, " ");
        }
        args[arg_count] = NULL;

        // Reject empty commands
        if (arg_count == 0) {
            continue;
        }

        // Separate background processes
        int is_background = 0;
        if (strcmp(args[arg_count - 1], "&") == 0) {
            is_background = 1;
            args[arg_count - 1] = NULL;
            arg_count--;
        }

        if (foreground_only_mode) {
            is_background = 0;
        }


        /* Requirement 3: Execute 3 Built-in Commands */

        // Built-in 1: exit
        if (strcmp(args[0], "exit") == 0) {
            for (int i = 0; i < bg_count; i++) {
                if (background_pids[i] > 0) {
                    kill(background_pids[i], SIGTERM);
                }
            }
            free(line);
            exit(0);
        }

        // Built-in 2: cd
        else if (strcmp(args[0], "cd") == 0) {
            if (args[1] == NULL) {
                chdir(getenv("HOME"));
            } else {
                if (chdir(args[1]) != 0) {
                    perror("cd() failed!");
                }
            }
            continue;
        }

        // Built-in 3: status
        else if (strcmp(args[0], "status") == 0) {
            if (fg_terminated_by_signal) {
                printf("Terminated by signal %d\n", last_fg_status);
            } else {
                printf("Exit value %d\n", last_fg_status);
            }
            fflush(stdout);
            continue;
        }


        /* Requirement 5: Support input and output redirection */
        char *input_file = NULL;
        char *output_file = NULL;
        int clean_args_idx = 0;
        char *exec_args[MAX_ARGS];

        // Parse input and output redirection
        for (int i = 0; i < arg_count; i++) {
            if (strcmp(args[i], "<") == 0) {
                input_file = args[i + 1];
                i++;
            } else if (strcmp(args[i], ">") == 0) {
                output_file = args[i + 1];
                i++;
            } else {
                exec_args[clean_args_idx] = args[i]; // Store argument for execution
                clean_args_idx++;
            }
        }
        exec_args[clean_args_idx] = NULL;

        // Redirect standard input if not specified by user
        if (is_background && input_file == NULL) input_file = "/dev/null";

        // Redirect standard output if not specified by user
        if (is_background && output_file == NULL) output_file = "/dev/null";

        pid_t spawnPid = fork();
        switch (spawnPid) {
            case -1:
                perror("fork() failed");
                last_fg_status = 1;
                fg_terminated_by_signal = 0;
                break;

            case 0: // Child process
                // Requirement 7: Signal adjustments inside child processes
                if (is_background == 0) {
                    signal(SIGINT, SIG_DFL); // Foreground child terminates on Ctrl-C
                    // SIG_DFL from https://man7.org/linux/man-pages/man2/sigaction.2.html
                } else {
                    signal(SIGINT, SIG_IGN); // Ignore Ctrl-C
                }
                signal(SIGTSTP, SIG_IGN);    // All children ignore Ctrl-Z

                // Implement input redirection
                if (input_file != NULL) {
                    int in_fd = open(input_file, O_RDONLY);
                    if (in_fd == -1) {
                        printf("Cannot open %s for input\n", input_file);
                        fflush(stdout);
                        _exit(1);
                    }
                    if (dup2(in_fd, STDIN_FILENO) == -1) {
                        perror("dup2 input failed");
                        _exit(1);
                    }
                    close(in_fd);
                }

                // Implement output redirection
                if (output_file != NULL) {
                    // 0644 Owner can read and write the file, group/other can read
                    int out_fd = open(output_file, O_WRONLY | O_CREAT | O_TRUNC, 0644);
                    if (out_fd == -1) {
                        printf("Cannot open %s for output\n", output_file);
                        fflush(stdout);
                        _exit(1);
                    }
                    if (dup2(out_fd, STDOUT_FILENO) == -1) {
                        perror("dup2 output failed");
                        _exit(1);
                    }
                    close(out_fd);
                }

                // Requirement 4: Execute using a function from the exec() family
                if (execvp(exec_args[0], exec_args) == -1) {
                    printf("%s: Command cannot be executed.\n", exec_args[0]);
                    fflush(stdout);
                    _exit(1); // Close all files and clean up the process
                }
                break;


            default: // Parent process
                // Requirement 6: Handle Foreground and Background process logic
                if (!is_background) {
                    int child_status = 0;
                    waitpid(spawnPid, &child_status, 0); // Wait for foreground child

                    if (WIFEXITED(child_status)) {
                        last_fg_status = WEXITSTATUS(child_status);
                        fg_terminated_by_signal = 0;
                    } else if (WIFSIGNALED(child_status)) {
                        last_fg_status = WTERMSIG(child_status);
                        fg_terminated_by_signal = 1;
                        printf("Terminated by signal %d\n", last_fg_status);
                        fflush(stdout);
                    }
                } else {
                    printf("Background pid is %d\n", spawnPid);
                    fflush(stdout);
                    background_pids[bg_count++] = spawnPid;
                }
                break;
        }
    }

    free(line);
    return 0;
}
