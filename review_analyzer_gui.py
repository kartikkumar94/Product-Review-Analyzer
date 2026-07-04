import tkinter as tk
from tkinter import ttk, scrolledtext
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer


class ReviewAnalyzerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Product Review Analyzer")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        self.root.configure(bg="#f5f5f5")

        # Initialize VADER
        self._initialize_analyzer()

        # Build UI
        self._build_ui()

    def _initialize_analyzer(self):
        """Initialize the sentiment intensity analyzer"""
        try:
            # Download VADER lexicon (only needed once)
            nltk.download("vader_lexicon", quiet=True)
            self.sia = SentimentIntensityAnalyzer()
            self.analyzer_ready = True
        except Exception as e:
            self.sia = None
            self.analyzer_ready = False
            self.error_message = str(e)

    def _build_ui(self):
        """Build the user interface"""
        # Title
        title_frame = ttk.Frame(self.root, padding=(20, 20, 20, 10))
        title_frame.pack(fill=tk.X)

        title_label = ttk.Label(
            title_frame,
            text="Product Review Analyzer",
            font=("Segoe UI", 20, "bold"),
        )
        title_label.pack()

        subtitle_label = ttk.Label(
            title_frame,
            text="Classify your review as Positive, Negative, or Neutral",
            font=("Segoe UI", 10),
        )
        subtitle_label.pack(pady=(5, 0))

        # Input section
        input_frame = ttk.Frame(self.root, padding=(20, 10))
        input_frame.pack(fill=tk.BOTH, expand=True)

        input_label = ttk.Label(
            input_frame, text="Enter your product review:", font=("Segoe UI", 11)
        )
        input_label.pack(anchor=tk.W, pady=(0, 5))

        # Text input area
        self.text_area = scrolledtext.ScrolledText(
            input_frame, wrap=tk.WORD, font=("Segoe UI", 10), height=12
        )
        self.text_area.pack(fill=tk.BOTH, expand=True, pady=5)
        self.text_area.insert(
            tk.END, "This product is amazing! I love it and would definitely buy again!"
        )

        # Button frame
        button_frame = ttk.Frame(input_frame)
        button_frame.pack(fill=tk.X, pady=15)

        analyze_button = ttk.Button(
            button_frame, text="Analyze Review", command=self.analyze
        )
        analyze_button.pack(side=tk.LEFT, padx=(0, 5))

        clear_button = ttk.Button(button_frame, text="Clear", command=self.clear)
        clear_button.pack(side=tk.LEFT)

        # Results section
        results_frame = ttk.LabelFrame(
            self.root, text="Results", padding=(20, 15), style="Card.TLabelframe"
        )
        results_frame.pack(fill=tk.X, padx=20, pady=10)

        # Result label (Positive/Negative/Neutral)
        self.result_label = ttk.Label(
            results_frame, text="—", font=("Segoe UI", 16, "bold")
        )
        self.result_label.pack(pady=5)

        # Compound score
        self.compound_label = ttk.Label(
            results_frame, text="Compound Score: —", font=("Segoe UI", 10)
        )
        self.compound_label.pack(pady=2)

        # Detailed scores frame
        scores_frame = ttk.Frame(results_frame)
        scores_frame.pack(fill=tk.X, pady=10)

        # Positive score
        pos_frame = ttk.Frame(scores_frame)
        pos_frame.pack(fill=tk.X, pady=2)
        ttk.Label(pos_frame, text="Positive:", font=("Segoe UI", 9, "bold")).pack(
            side=tk.LEFT
        )
        self.pos_label = ttk.Label(pos_frame, text="—", font=("Segoe UI", 9))
        self.pos_label.pack(side=tk.RIGHT)

        # Neutral score
        neu_frame = ttk.Frame(scores_frame)
        neu_frame.pack(fill=tk.X, pady=2)
        ttk.Label(neu_frame, text="Neutral:", font=("Segoe UI", 9, "bold")).pack(
            side=tk.LEFT
        )
        self.neu_label = ttk.Label(neu_frame, text="—", font=("Segoe UI", 9))
        self.neu_label.pack(side=tk.RIGHT)

        # Negative score
        neg_frame = ttk.Frame(scores_frame)
        neg_frame.pack(fill=tk.X, pady=2)
        ttk.Label(neg_frame, text="Negative:", font=("Segoe UI", 9, "bold")).pack(
            side=tk.LEFT
        )
        self.neg_label = ttk.Label(neg_frame, text="—", font=("Segoe UI", 9))
        self.neg_label.pack(side=tk.RIGHT)

        # Progress bars for visualization
        bars_frame = ttk.Frame(results_frame)
        bars_frame.pack(fill=tk.X, pady=15)

        ttk.Label(bars_frame, text="Positive", font=("Segoe UI", 8)).pack(
            anchor=tk.W
        )
        self.pos_bar = ttk.Progressbar(
            bars_frame, mode="determinate", length=100, maximum=1.0
        )
        self.pos_bar.pack(fill=tk.X, pady=2)

        ttk.Label(bars_frame, text="Neutral", font=("Segoe UI", 8)).pack(
            anchor=tk.W, pady=(5, 0)
        )
        self.neu_bar = ttk.Progressbar(
            bars_frame, mode="determinate", length=100, maximum=1.0
        )
        self.neu_bar.pack(fill=tk.X, pady=2)

        ttk.Label(bars_frame, text="Negative", font=("Segoe UI", 8)).pack(
            anchor=tk.W, pady=(5, 0)
        )
        self.neg_bar = ttk.Progressbar(
            bars_frame, mode="determinate", length=100, maximum=1.0
        )
        self.neg_bar.pack(fill=tk.X, pady=2)

        # Status bar
        status_frame = ttk.Frame(self.root, padding=(20, 5))
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)

        self.status_label = ttk.Label(
            status_frame, text="Ready", font=("Segoe UI", 9)
        )
        self.status_label.pack(side=tk.LEFT)

        # Show initial status
        if not self.analyzer_ready:
            self.status_label.configure(
                text=f"Error: {self.error_message}", foreground="red"
            )
        else:
            self.status_label.configure(text="Analyzer ready", foreground="green")

        # Footer
        footer_label = ttk.Label(
            status_frame,
            text="Powered by VADER Sentiment",
            font=("Segoe UI", 8),
        )
        footer_label.pack(side=tk.RIGHT)

    def analyze(self):
        """Analyze the current review text"""
        if not self.analyzer_ready or self.sia is None:
            self.status_label.configure(
                text="Analyzer not ready. Please check installation.", foreground="red"
            )
            return

        # Get text
        review_text = self.text_area.get("1.0", tk.END).strip()

        if not review_text:
            self.status_label.configure(
                text="Please enter a review to analyze", foreground="orange"
            )
            return

        # Analyze
        try:
            scores = self.sia.polarity_scores(review_text)
            compound = scores["compound"]

            # Classify
            if compound >= 0.05:
                label = "POSITIVE"
                color = "#2e7d32"  # Green
            elif compound <= -0.05:
                label = "NEGATIVE"
                color = "#c62828"  # Red
            else:
                label = "NEUTRAL"
                color = "#f57c00"  # Orange

            # Update UI
            self.result_label.configure(text=label, foreground=color)
            self.compound_label.configure(text=f"Compound Score: {compound:.3f}")

            # Update detailed scores
            pos_score = scores["pos"]
            neu_score = scores["neu"]
            neg_score = scores["neg"]

            self.pos_label.configure(text=f"{pos_score:.3f}")
            self.neu_label.configure(text=f"{neu_score:.3f}")
            self.neg_label.configure(text=f"{neg_score:.3f}")

            # Update progress bars
            self.pos_bar["value"] = pos_score
            self.neu_bar["value"] = neu_score
            self.neg_bar["value"] = neg_score

            # Update status
            self.status_label.configure(text="Analysis complete", foreground="green")

        except Exception as e:
            self.status_label.configure(text=f"Error: {str(e)}", foreground="red")

    def clear(self):
        """Clear the text area and results"""
        self.text_area.delete("1.0", tk.END)
        self.result_label.configure(text="—", foreground="black")
        self.compound_label.configure(text="Compound Score: —")
        self.pos_label.configure(text="—")
        self.neu_label.configure(text="—")
        self.neg_label.configure(text="—")
        self.pos_bar["value"] = 0
        self.neu_bar["value"] = 0
        self.neg_bar["value"] = 0
        self.status_label.configure(text="Cleared", foreground="black")


def main():
    """Main entry point"""
    root = tk.Tk()
    app = ReviewAnalyzerApp(root)
    root.mainloop()


# Run the app
if __name__ == "__main__":
    main()