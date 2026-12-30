export async function fetchPosts(endpoint, params) {
    const url = new URL(endpoint, window.location.href);
    url.search = params.toString();
    const response = await fetch(url);

    if (!response.ok) throw new Error(`HTTP Error: ${response.status}`);

    return response.json();
}