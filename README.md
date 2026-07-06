# High-Scale-Anomaly-Detection-Engine

⚡ High-Scale Anomaly Detection Engine: Python Iteration vs. NumPy Vectorization
A high-performance data processing engine built to detect statistical anomalies in massive datasets (e.g., server latency logs, financial transactions) in milliseconds.
This project demonstrates the critical Data Engineering mindset shift required before transitioning to distributed computing frameworks like PySpark: moving from iterative, row-by-row processing to C-level vectorized array broadcasting.

🧠 The Engineering Concept
When processing millions of records, standard Python for loops become a severe bottleneck. This project was built in two phases to benchmark and solve this exact problem, ultimately wrapping the optimized solution in a production-ready REST API.

Phase 1: The Bottleneck (Pure Python Implementation)
In the initial iteration, the engine simulated 5,000,000 server response logs. To find statistical anomalies (Z-Score > 3), it utilized standard Python lists and for loops.
The Math: Calculated the Mean and Standard Deviation using iterative summation.
The Flaw: Applying the Z-score formula (x - mean) / std to 5 million records row-by-row caused the CPU to heavily throttle, taking several seconds to complete.

Phase 2: The Optimization (NumPy Vectorization)
To achieve enterprise-grade speed, the standard Python loops were completely stripped out and replaced with NumPy.
Array Broadcasting: Instead of looping, the math equation was applied to all 5 million records at the exact same microsecond in memory.
Boolean Masking: Anomalies were filtered out instantly without a single if statement.
The Result: The vectorized engine executed the exact same mathematical logic in a fraction of a second, resulting in a ~40x performance speedup.
