#!/bin/bash
# GitHub Push Script for Future-Self Recommender

echo "========================================"
echo "GitHub Repository Setup and Push"
echo "========================================"

echo "Instructions:"
echo "1. Create a new repository on GitHub: https://github.com/new"
echo "2. Name it something like 'future-self-recommender'"
echo "3. Copy the repository URL"
echo ""

# Customize these values
USERNAME="your_github_username"
REPO_NAME="future-self-recommender"

echo "Setting up remote repository..."
git remote set-url origin "https://github.com/$USERNAME/$REPO_NAME.git"

echo ""
echo "Current remote configuration:"
git remote -v

echo ""
echo "Pushing to GitHub..."
git push -u origin main

echo ""
echo "========================================"
echo "Push completed!"
echo "Visit: https://github.com/$USERNAME/$REPO_NAME"
echo "========================================"