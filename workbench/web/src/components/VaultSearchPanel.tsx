import { api, errorMessage } from '../api/client';
import { useAsync } from '../hooks/useAsync';
import { useDebouncedValue } from '../hooks/useDebouncedValue';
import type { VaultSearchHit } from '../types';

interface VaultSearchPanelProps {
  /** Query lifted from the page search box; empty disables the panel. */
  query: string;
}

const MATCH_LABEL: Record<string, string> = {
  fts: 'FTS 全文匹配',
  like: '短词匹配',
  rrf: '融合排序',
  embed: '向量匹配',
};

export function VaultSearchPanel({ query }: VaultSearchPanelProps) {
  const debounced = useDebouncedValue(query.trim(), 300);
  const enabled = debounced.length >= 2;
  const { data, error, loading } = useAsync(
    () => (enabled ? api.vaultSearch(debounced) : Promise.resolve(null)),
    [debounced, enabled],
  );

  if (!enabled) return null;

  const hits: VaultSearchHit[] = data?.hits ?? [];

  return (
    <section className="panel" aria-label="Vault full-text search">
      <header className="panel-header">
        <h2>Vault 全文检索</h2>
        <p className="panel-sub">
          FTS5 trigram 索引，覆盖私库同步的全部技能；短于 3 字符时自动退回 LIKE 匹配。
        </p>
      </header>
      {loading && !data ? (
        <p className="state-hint" role="status">
          检索中…
        </p>
      ) : error ? (
        <p className="state-hint" role="alert">
          检索失败：{errorMessage(error)}
          <span className="cell-sub">（索引缺失时服务端会自动构建一次，可重试）</span>
        </p>
      ) : hits.length === 0 ? (
        <p className="state-hint">没有匹配「{debounced}」的技能。</p>
      ) : (
        <ul className="vault-hit-list">
          {hits.map((hit) => (
            <li key={hit.path} className="vault-hit">
              <div className="vault-hit-head">
                <strong>{hit.title || hit.name || hit.path}</strong>
                <span className="badge">{hit.category || '—'}</span>
                <span className="cell-sub" title={`matched_by=${hit.matched_by}`}>
                  {MATCH_LABEL[hit.matched_by] || hit.matched_by} · {hit.score}
                </span>
              </div>
              <span className="mono cell-truncate vault-hit-path" title={hit.path}>
                docs/skills-from-vault/{hit.path}
              </span>
              {hit.snippet && <p className="cell-clamp vault-hit-snippet">{hit.snippet}</p>}
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}