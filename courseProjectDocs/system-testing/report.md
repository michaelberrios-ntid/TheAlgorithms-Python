# System Testing

## Sorting System Test
**author:** Daniel Arcega

**notebook:** `sorting-comparison.ipynb`

### Ideology
`TheAlgorithms/Python` is not designed to be imported and integrated
into another project. Instead, its purpose is to act as a standalone, educational collection of various algorithms and equations.
Therefore, my system test mimics how an investigative user would utilize the repository.

### Test Scope and Coverage
The `sorting-comparison` notebook tests the validity of implemented sorting algorithms, the ability to utilize different algorithms consecutively, 
and the ability to use this repository as a learning tool. It mimics how a user might use different algorithms to learn.

### Test Case Summary
|Title| Pre-conditions| Test Steps                                           | Expected Results                                                 |
------|---------------|------------------------------------------------------|------------------------------------------------------------------|
|Sorting Algorithm Comparison| User has access to TheAlgorithms/Python repository | Import relevant packages, write test code, run tests | All algorithms successfully run, data is collected and presented |

### Execution and results
Algorithm modules were imported with a 100% success rate. All methods were run without issue. Time data was processed and tabulated.

Of the 17 sorting methods, 16 methods correctly sorted all arrays. `comb_sort` was the lone outlier, resulting in a **94%** rate of success.

### How to run `sorting_comparison`
1. Ensure jupyter is installed on your repository
```
uv add --dev jupyter
```
2. Open `sorting_comparison.ipynb`
3. Run jupyter server
```angular2html
uv run --with jupyter jupyter lab
```

4. Attach the notebook to the kernel (various methods avaiable)
5. Run all cells

## File Transfer System Test

**author:** Michael Berrios

**notebook:** `file_transfer_system_testing.ipynb`

### Ideology

The file transfer application in `TheAlgorithms/Python` provides a standalone implementation of file transmission between a server and a client using TCP sockets. The system test mimics how a user would utilize the application to transfer files between two independent processes.

A black-box testing approach was implemented by executing the sender and receiver programs through their command-line interfaces without directly accessing their internal functions or modifying the original source code.

### Test Scope and Coverage

The `file_transfer_system_testing` notebook evaluates the end-to-end functionality of the file transfer application, including connection establishment, file transmission, data integrity, boundary conditions, and failure handling.

Temporary directories are used to isolate test data and prevent modifications to the original repository files. File integrity is verified through byte-for-byte comparison between the original and received files.

### Test Case Summary

| Title | Pre-conditions | Test Steps | Expected Results |
|---|---|---|---|
| Unicode Text File Transfer | Server available and sample text file exists | Start server, execute client, compare files | Received file is identical to the original, including Unicode characters and emojis |
| Large File Transfer | Server available and 1 MiB file generated | Start server, execute client, compare files | Entire file is transferred without data loss or corruption |
| Empty File Transfer | Server available and empty file generated | Start server, execute client, verify destination file | Destination file is successfully created with 0 bytes |
| Server Unavailable | Server is not running | Execute client and verify exit code and destination file | Connection is refused, client terminates with a non-zero exit code, and no destination file is created |

### Execution and Results

The system tests were initially implemented and validated using pytest before being migrated into a Jupyter Notebook for interactive execution, documentation, and reproducibility.

| Test Case | Result |
|---|---|
| Unicode Text File Transfer | Passed |
| Large File Transfer | Passed |
| Empty File Transfer | Passed |
| Server Unavailable | Passed |

All four system test cases passed, resulting in a **100%** success rate for the four defined scenarios.

The application successfully transferred files of varying sizes and contents without data loss or corruption. Additionally, the client behaved as expected when the server was unavailable.

### Discovered System Limitation

During preliminary system testing, it was discovered that the server could not immediately restart after a successful file transfer. Attempting to restart the server resulted in the following error:

```text
OSError: [Errno 98] Address already in use
```

Further investigation confirmed that the TCP connection remained in the `TIME_WAIT` state for approximately 60 seconds, temporarily preventing the server from binding to port `12312`.

To accommodate this behavior, a helper function was implemented to programmatically check port availability before starting the server. The function checks the port every second until it becomes available or a timeout of 120 seconds is reached.

Although this approach allowed all four system tests to execute successfully, it increased the overall execution time. The original application source code was not modified, and the server restart limitation remains unresolved.

### How to run `file_transfer_system_testing`

1. Ensure Jupyter is installed in the repository.
2. From the repository root, start the Jupyter server:

```bash
uv run jupyter lab
```

3. Open `file_transfer_system_testing.ipynb`.
4. Attach the notebook to the Python kernel.
5. Ensure no other application is using TCP port `12312`.
6. Run all cells.

**Note:** The notebook may take approximately two minutes or longer to complete due to the TCP `TIME_WAIT` state between consecutive file transfer tests.