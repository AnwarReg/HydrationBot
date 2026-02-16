# Project Status: "Liquid Love" Hydration Bot (Serverless Edition)

## Architecture Overview
The project has been streamlined to a single-file serverless architecture, designed for zero-cost and zero-maintenance on AWS Free Tier.

### Core Component: AWS Lambda Function (`lambda_function.py`)
*   **Purpose**: "Fire-and-forget" hydration reminders.
*   **Operating Cost**: $0.00 (AWS Free Tier).
*   **Runtime**: Python 3.10+
*   **Dependencies**: Zero. Uses `urllib` (built-in) instead of `requests` to allow direct editing in the AWS Console.
*   **Logic**:
    *   **Time Awareness**: Calculates US/Eastern (EST) time.
    *   **Active Window**: Only executes logic between **08:00 AM and 08:00 PM EST**.
    *   **Content**: Selects a random message from an internal list of Math/CS puns (e.g., "Memory leak detected: Refill coolant immediately").
    *   **Output**: Sends a POST request to Simplepush API.

### Infrastructure
*   **Compute**: AWS Lambda.
*   **Trigger**: EventBridge Scheduler running every 2 hours.
*   **Configuration**: Environment Variable `SIMPLEPUSH_KEY`.

## Completed Work
1.  **Refactoring**: Removed all local polling loops, JSON databases, and external dependencies (`urllib` only).
2.  **Logic Update**: Updated time window to strictly follow 8 AM - 8 PM EST.
3.  **Cleanup**: Deleted legacy local bot files (`water_bot.py`, `messages.py`, `data.json`).
4.  **Documentation**: Created `DEPLOYMENT.md` with step-by-step instructions for AWS setup.

## Next Steps (Deployment)
1.  **Create Lambda**: Copy `lambda_function.py` to a new AWS Lambda function.
2.  **Set Environment Variable**: Add `SIMPLEPUSH_KEY` to the Lambda configuration.
3.  **Schedule**: Add an EventBridge trigger with the Cron expression: `cron(0 13-01/2 * * ? *)`.
4.  **Test**: Verify functioning using the AWS "Test" button.

See `DEPLOYMENT.md` for the detailed click-by-click guide.
