<script lang="ts">
  // In Svelte 5, you MUST use $state() for the UI to update
  let code = $state("");
  let result = $state("");
  let loading = $state(false);

  async function analyze() {
    if (!code) return alert("Please paste some code first!");
    
    loading = true;
    result = ""; 

    try {
      const res = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ code })
      });

      if (!res.ok) throw new Error("Backend error");

      const data = await res.json();
      result = data.result;
    } catch (err) {
      console.error(err);
      result = "Error: Could not connect to backend. Check CORS in main.py.";
    } finally {
      loading = false;
    }
  }
</script>

<div class="p-4 max-w-4xl mx-auto">
  <h1 class="text-2xl font-bold mb-4">Code Quality Checker</h1>

  <textarea
    bind:value={code}
    class="textarea textarea-bordered w-full h-64 font-mono"
    placeholder="Paste your code here..."
    disabled={loading}
  ></textarea>

  <!-- Svelte 5 uses 'onclick' instead of 'on:click' -->
  <button 
    class="btn btn-primary mt-3 w-full sm:w-auto" 
    onclick={analyze} 
    disabled={loading}
  >
    {#if loading}
      <span class="loading loading-spinner"></span>
      Analyzing...
    {:else}
      Analyze Code
    {/if}
  </button>

  {#if result}
    <div class="mt-6 p-4 border rounded-lg bg-base-200 prose max-w-none">
        <h2 class="text-primary font-bold">Analysis Report:</h2>
        <!-- This preserves formatting and uses the Typography plugin styles -->
        <div class="whitespace-pre-wrap">{result}</div>
    </div>
  {/if}
</div>
