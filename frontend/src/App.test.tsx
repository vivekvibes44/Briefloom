
import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import App from "./App";

describe("Briefloom application", () => {
  it("renders the application heading", () => {
    render(<App />);

    expect(
      screen.getByRole("heading", { name: "Briefloom" }),
    ).toBeInTheDocument();
  });

  it("renders the application description", () => {
    render(<App />);

    expect(
      screen.getByText("Your local-first AI research assistant."),
    ).toBeInTheDocument();
  });
});
