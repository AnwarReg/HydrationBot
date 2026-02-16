# Deploying "Liquid Love" to AWS

This guide explains how to deploy the single-file serverless hydration bot.

## Prerequisites
1.  **AWS Account** (Free Tier is sufficient).
2.  **Simplepush App** installed on your phone.
3.  **Simplepush Key** (Get this from the app).

## Step 1: Create the Lambda Function
1.  Log in to the **AWS Console**.
2.  Navigate to **Lambda** > **Create function**.
3.  Select **Author from scratch**.
4.  **Function name**: `LiquidLoveBot`
5.  **Runtime**: `Python 3.10` (or newer).
6.  **Architecture**: `x86_64` (default).
7.  Click **Create function**.

## Step 2: Add the Code
1.  In the **Code source** editor, double-click `lambda_function.py`.
2.  Copy and paste the entire content of the local `lambda_function.py` file into the editor.
3.  Click **Deploy** (Orange button).

## Step 3: Configure Environment Variables
1.  Go to the **Configuration** tab.
2.  Select **Environment variables** (Left menu).
3.  Click **Edit** -> **Add environment variable**.
    *   **Key**: `SIMPLEPUSH_KEY`
    *   **Value**: *[Your 6-digit Simplepush Key]*
4.  Click **Save**.

## Step 4: Adjust Settings
1.  Go to **Configuration** -> **General configuration**.
2.  Click **Edit**.
3.  Change **Timeout** to `10` seconds.
4.  Click **Save**.

## Step 5: Schedule the Bot (EventBridge)
1.  Go to the **Configuration** tab.
2.  Select **Triggers** (Left menu).
3.  Click **Add trigger**.
4.  Source: Select **EventBridge (CloudWatch Events)**.
5.  Select **Create a new rule**.
6.  **Rule name**: `LiquidLoveSchedule`
7.  **Rule type**: **Schedule expression**.
8.  **Schedule expression**: 
    ```
    cron(0 13-01/2 * * ? *)
    ```
    *(Translation: Every 2 hours, starting at 13:00 UTC (8 AM EST) until 01:00 UTC (8 PM EST))*
9.  Click **Add**.

## Step 6: Test
1.  In the **Test** tab of the Lambda function.
2.  Create a generic test event (the default JSON is fine).
3.  Click **Test**.
    *   If it is between 8 AM - 8 PM EST, it should say "Hydration reminder sent!".
    *   If outside hours, it should say "Outside active hours".

## Architecture
*   **Cost**: $0.00 / month (Free Tier).
*   **Logic**: Checks US/Eastern time. Only sends between 08:00 - 20:00.
*   **Content**: Random Math/CS puns embedded in the code.
