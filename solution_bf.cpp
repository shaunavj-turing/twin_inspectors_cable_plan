#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <queue>
#include <vector>

using namespace std;

/*
  Brute-force baseline (intentionally non-optimal):

  Enumerates all labeled trees on n vertices using Prüfer sequences (n^(n-2) trees),
  checks the two "inspector" connectivity constraints, and takes the minimum cost.

  This is only feasible for very small n (roughly n <= 9 in practice).
*/

static int n;
static vector<long long> posCoord;
static vector<char> colorChar;

static long long bestCost = numeric_limits<long long>::max() / 4;

static bool isConnectedAfterRemoving(const vector<vector<int>> &adj, char removedColor) {
    int remainingCount = 0;
    int start = -1;

    for (int i = 0; i < n; i++) {
        if (colorChar[i] != removedColor) {
            remainingCount++;
            if (start == -1) {
                start = i;
            }
        }
    }

    if (remainingCount <= 1) {
        return true;
    }

    vector<char> vis(n, 0);
    queue<int> q;
    vis[start] = 1;
    q.push(start);

    int visitedCount = 0;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        visitedCount++;

        for (int v : adj[u]) {
            if (colorChar[v] == removedColor) {
                continue; // Edges incident to removed nodes are deleted.
            }
            if (!vis[v]) {
                vis[v] = 1;
                q.push(v);
            }
        }
    }

    return visitedCount == remainingCount;
}

static void evaluatePrufer(const vector<int> &prufer) {
    vector<int> deg(n, 1);
    for (int x : prufer) {
        deg[x]++;
    }

    vector<vector<int>> adj(n);
    long long cost = 0;

    auto addEdge = [&](int u, int v) {
        adj[u].push_back(v);
        adj[v].push_back(u);
        cost += llabs(posCoord[u] - posCoord[v]);
    };

    vector<int> workDeg = deg;

    // Decode Prüfer sequence (naive O(n^2) leaf selection per tree).
    for (int x : prufer) {
        int leaf = -1;
        for (int i = 0; i < n; i++) {
            if (workDeg[i] == 1) {
                leaf = i;
                break;
            }
        }
        // For a valid Prüfer sequence, a leaf must always exist.
        assert(leaf != -1);

        addEdge(leaf, x);
        workDeg[leaf]--;
        workDeg[x]--;
    }

    int u = -1, v = -1;
    for (int i = 0; i < n; i++) {
        if (workDeg[i] == 1) {
            if (u == -1) {
                u = i;
            } else {
                v = i;
            }
        }
    }
    assert(u != -1 && v != -1);
    addEdge(u, v);

    // Inspector constraints
    if (!isConnectedAfterRemoving(adj, 'R')) {
        return;
    }
    if (!isConnectedAfterRemoving(adj, 'B')) {
        return;
    }

    bestCost = min(bestCost, cost);
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    cin >> n;
    posCoord.resize(n);
    colorChar.resize(n);

    for (int i = 0; i < n; i++) {
        cin >> posCoord[i] >> colorChar[i];
    }

    if (n <= 1) {
        cout << 0 << "\n";
        return 0;
    }

    // Enumerate all Prüfer sequences of length n-2 (base-n counter).
    int m = n - 2;
    vector<int> prufer(max(0, m), 0);

    while (true) {
        evaluatePrufer(prufer);

        if (m == 0) {
            break;
        }

        int idx = m - 1;
        while (idx >= 0 && prufer[idx] == n - 1) {
            prufer[idx] = 0;
            idx--;
        }
        if (idx < 0) {
            break;
        }
        prufer[idx]++;
    }

    // For valid inputs, a feasible solution should always exist.
    // Still, keep a fallback.
    if (bestCost >= numeric_limits<long long>::max() / 10) {
        cout << -1 << "\n";
    } else {
        cout << bestCost << "\n";
    }

    return 0;
}