import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
    setResult("");
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    setLoading(true);
    try {
      const res = await fetch("http://localhost:8000/analyze-image", {
        method: "POST",
        body: formData,
      });

      const data = await res.json();
      console.log("Backend response:", data);  
      setResult(data.result || "No result from model");
    } catch (err) {
      console.error(err);
      setResult("Error talking to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: "1rem", fontFamily: "sans-serif" }}>
      <h1>GenCap: AI Caption Generator</h1>

      <form onSubmit={handleSubmit}>
        <input type="file" accept="image/*" onChange={handleFileChange} />
        <button type="submit" disabled={!file || loading}>
          {loading ? "Analyzing..." : "Upload & Analyze"}
        </button>
      </form>

      {result && (
        <div style={{ marginTop: "1rem", whiteSpace: "pre-wrap" }}>
          <h3>Model Output:</h3>
          <p>{result}</p>
        </div>
      )}
    </div>
  );
}

export default App;
