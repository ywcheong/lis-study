#!/usr/bin/env python3
"""
LIS Study Grading Script

This script runs all test cases for each LIS problem and reports results.
Usage: python grade.py [problem_name]
       python grade.py --all (default)
"""

import os
import subprocess
import sys
from pathlib import Path
from typing import List, Tuple

# Colors for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'


def get_problem_dirs() -> List[Path]:
    """Get all problem directories (lis-*)."""
    base_dir = Path(__file__).parent
    return sorted([d for d in base_dir.iterdir() if d.is_dir() and d.name.startswith('lis-')])


def get_test_cases(problem_dir: Path) -> List[Tuple[Path, Path]]:
    """Get all test case pairs (question, answer) for a problem."""
    test_cases = []
    for question_file in sorted(problem_dir.glob('*.question.txt')):
        answer_file = problem_dir / question_file.name.replace('.question.txt', '.answer.txt')
        if answer_file.exists():
            test_cases.append((question_file, answer_file))
    return test_cases


def normalize_output(output: str) -> str:
    """Normalize output for comparison (strip whitespace, handle different formats)."""
    # Remove trailing whitespace and normalize spaces
    output = output.strip()
    # Split by whitespace and rejoin with single space
    tokens = output.split()
    return ' '.join(tokens)


def run_test(problem_dir: Path, question_file: Path, answer_file: Path) -> Tuple[bool, str, str]:
    """Run a single test case and return (passed, expected, actual)."""
    solve_script = problem_dir / 'solve.py'
    
    if not solve_script.exists():
        return False, "", "solve.py not found"
    
    # Read input
    with open(question_file, 'r') as f:
        input_data = f.read()
    
    # Read expected output
    with open(answer_file, 'r') as f:
        expected = normalize_output(f.read())
    
    # Run solve.py
    try:
        result = subprocess.run(
            [sys.executable, str(solve_script)],
            input=input_data,
            capture_output=True,
            text=True,
            timeout=10,
            cwd=str(problem_dir)
        )
        actual = normalize_output(result.stdout)
        
        # Compare
        passed = actual == expected
        return passed, expected, actual
        
    except subprocess.TimeoutExpired:
        return False, expected, "TIMEOUT"
    except Exception as e:
        return False, expected, f"ERROR: {str(e)}"


def grade_problem(problem_dir: Path) -> Tuple[int, int]:
    """Grade a single problem and return (passed, total)."""
    problem_name = problem_dir.name
    test_cases = get_test_cases(problem_dir)
    
    if not test_cases:
        print(f"  {YELLOW}⚠ No test cases found{RESET}")
        return 0, 0
    
    passed = 0
    total = len(test_cases)
    
    for question_file, answer_file in test_cases:
        test_name = question_file.stem.replace('.question', '')
        success, expected, actual = run_test(problem_dir, question_file, answer_file)
        
        if success:
            print(f"  {GREEN}✓{RESET} Test {test_name}")
            passed += 1
        else:
            print(f"  {RED}✗{RESET} Test {test_name}")
            print(f"    {BLUE}Expected:{RESET} {expected}")
            print(f"    {BLUE}Actual:{RESET}   {actual}")
    
    return passed, total


def main():
    # Parse arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == '--all':
            problems = get_problem_dirs()
        else:
            # Grade specific problem
            problem_name = sys.argv[1]
            base_dir = Path(__file__).parent
            problem_dir = base_dir / problem_name
            if not problem_dir.exists():
                print(f"{RED}Error: Problem '{problem_name}' not found{RESET}")
                sys.exit(1)
            problems = [problem_dir]
    else:
        # Default: grade all
        problems = get_problem_dirs()
    
    if not problems:
        print(f"{YELLOW}No problems found{RESET}")
        sys.exit(0)
    
    # Grade each problem
    total_passed = 0
    total_tests = 0
    problem_results = []
    
    for problem_dir in problems:
        print(f"\n{BLUE}{'='*50}{RESET}")
        print(f"{BLUE}Problem: {problem_dir.name}{RESET}")
        print(f"{BLUE}{'='*50}{RESET}")
        
        passed, total = grade_problem(problem_dir)
        total_passed += passed
        total_tests += total
        problem_results.append((problem_dir.name, passed, total))
        
        if total > 0:
            percentage = (passed / total) * 100
            color = GREEN if passed == total else (YELLOW if passed > 0 else RED)
            print(f"\n  {color}Result: {passed}/{total} ({percentage:.0f}%){RESET}")
    
    # Summary
    print(f"\n{BLUE}{'='*50}{RESET}")
    print(f"{BLUE}SUMMARY{RESET}")
    print(f"{BLUE}{'='*50}{RESET}")
    
    for name, passed, total in problem_results:
        if total > 0:
            percentage = (passed / total) * 100
            color = GREEN if passed == total else (YELLOW if passed > 0 else RED)
            status = "✓" if passed == total else "✗"
            print(f"  {color}{status}{RESET} {name}: {passed}/{total} ({percentage:.0f}%)")
    
    print(f"\n{BLUE}Total: {total_passed}/{total_tests}{RESET}")
    
    # Exit code
    sys.exit(0 if total_passed == total_tests else 1)


if __name__ == '__main__':
    main()
