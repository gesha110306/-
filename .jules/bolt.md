# Bolt's Journal - HostPilot AI Performance Optimization

## 2026-07-21 - [Bcrypt Hash Verification Performance Optimization]
**Learning:** In local development and unit/integration testing environments, password hashing using standard bcrypt rounds (defaulting to 12) takes considerable CPU time. In this specific single-owner private application, the test suite verifies registration and login workflows which is the primary bottleneck of the test suite (taking ~1.15 seconds for a single test case).
By lowering bcrypt rounds specifically during testing or development, the hashing operation takes less than 1ms instead of ~300ms, making the test suite execute much faster and more resource efficient without compromising production security when deployed.
**Action:** Configure passlib CryptContext to dynamically adjust bcrypt configuration (specifically, rounds/work factor) based on environmental settings (such as APP_ENV/testing).
