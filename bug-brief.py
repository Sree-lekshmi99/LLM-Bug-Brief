import os
import json
from pathlib import Path
import typer
from dotenv import load_dotenv

from prompts import (
    SYSTEM_PROMPT,
    SUMMARIZE_PROMPT,
    EXTRACT_PROMPT,
    REWRITE_PROMPT,
    LABELS_PROMPT,
)

app = typer.Typer(add_completion=False)


def read_text(path: Path) -> str:
    if not path.exists():
        raise typer.BadParameter(f"File not found: {path}")
    return path.read_text(encoding="utf-8").strip()


def ensure_api_key() -> None:
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        raise typer.BadParameter("Missing OPENAI_API_KEY (set env var or add .env).")


def call_llm(user_text: str, mode_prompt: str, model: str, temperature: float) -> str:
    from openai import OpenAI

    ensure_api_key()
    client = OpenAI()

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"{mode_prompt}\n\n--- BUG REPORT ---\n{user_text}"},
    ]

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
    )
    return resp.choices[0].message.content.strip()


def print_json_pretty(text: str) -> None:
    try:
        obj = json.loads(text)
        typer.echo(json.dumps(obj, indent=2, ensure_ascii=False))
    except Exception:
        typer.echo(text)


@app.command()
def summarize(
    file: Path = typer.Argument(..., help="Path to bug report text file"),
    model: str = typer.Option("gpt-4o-mini", help="Model name"),
    temperature: float = typer.Option(0.2, help="Lower is more deterministic"),
):
    text = read_text(file)
    out = call_llm(text, SUMMARIZE_PROMPT, model=model, temperature=temperature)
    typer.echo(out)


@app.command()
def extract(
    file: Path = typer.Argument(..., help="Path to bug report text file"),
    model: str = typer.Option("gpt-4o-mini", help="Model name"),
    temperature: float = typer.Option(0.0, help="Use 0 for structured output"),
):
    text = read_text(file)
    out = call_llm(text, EXTRACT_PROMPT, model=model, temperature=temperature)
    print_json_pretty(out)


@app.command()
def rewrite(
    file: Path = typer.Argument(..., help="Path to bug report text file"),
    model: str = typer.Option("gpt-4o-mini", help="Model name"),
    temperature: float = typer.Option(0.2, help="Low for stable formatting"),
):
    text = read_text(file)
    out = call_llm(text, REWRITE_PROMPT, model=model, temperature=temperature)
    typer.echo(out)


@app.command()
def labels(
    file: Path = typer.Argument(..., help="Path to bug report text file"),
    model: str = typer.Option("gpt-4o-mini", help="Model name"),
    temperature: float = typer.Option(0.0, help="Use 0 for JSON output"),
):
    text = read_text(file)
    out = call_llm(text, LABELS_PROMPT, model=model, temperature=temperature)
    print_json_pretty(out)


if __name__ == "__main__":
    app()
