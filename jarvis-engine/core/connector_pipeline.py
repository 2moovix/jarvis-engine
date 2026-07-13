from datetime import datetime
import uuid
import traceback


class ConnectorPipeline:

    def __init__(self, registry, memory_graph, obsidian_logger=None, logger=None):

        # =====================================================
        # DEPENDENCIES
        # =====================================================
        self.registry = registry
        self.graph = memory_graph
        self.obsidian = obsidian_logger
        self.logger = logger

    # =====================================================
    # MAIN PIPELINE ENTRY
    # =====================================================
    def ingest(self, connector_name: str, action: str):

        print(f"\n🌐 CONNECTOR PIPELINE → {connector_name}::{action}")

        try:

            # =====================================================
            # 1. GET CONNECTOR
            # =====================================================
            connector = self.registry.get(connector_name)

            if not connector:
                return {
                    "status": "failed",
                    "error": f"connector_not_found: {connector_name}"
                }

            # auto connect
            if not getattr(connector, "connected", False):
                connector.connect()

            # =====================================================
            # 2. ACTION EXECUTION
            # =====================================================
            if not hasattr(connector, action):
                return {
                    "status": "failed",
                    "error": f"action_not_found: {action}"
                }

            raw = getattr(connector, action)()

            # =====================================================
            # 3. NORMALIZATION
            # =====================================================
            event = self._normalize(connector_name, action, raw)

            # =====================================================
            # 4. MEMORY GRAPH
            # =====================================================
            node_id = None
            if self.graph:
                node_id = self.graph.add_node("external_event", event)

            # =====================================================
            # 5. OBSIDIAN SYNC (OPTIONAL)
            # =====================================================
            if self.obsidian:
                try:
                    self.obsidian.log_event(event)
                except:
                    pass

            # =====================================================
            # 6. MEMORY STORE
            # =====================================================
            self._store(event)

            # =====================================================
            # 7. LOGGER
            # =====================================================
            if self.logger:
                try:
                    self.logger({
                        "type": "connector_pipeline",
                        "event": event
                    })
                except:
                    pass

            # =====================================================
            # OUTPUT
            # =====================================================
            return {
                "status": "success",
                "node_id": node_id,
                "event": event
            }

        except Exception as e:

            return {
                "status": "failed",
                "error": str(e),
                "trace": traceback.format_exc()
            }

    # =====================================================
    # NORMALIZATION
    # =====================================================
    def _normalize(self, source, action, data):

        return {
            "id": str(uuid.uuid4()),
            "source": source,
            "action": action,
            "type": self._detect_type(data),
            "content": data,
            "importance": self._score(source, data),
            "tags": self._tag(data),
            "timestamp": datetime.now().isoformat()
        }

    # =====================================================
    # TYPE DETECTION
    # =====================================================
    def _detect_type(self, data):

        text = str(data).lower()

        if "instagram" in text or "reel" in text:
            return "instagram_event"

        if "saved" in text:
            return "saved_content"

        if "video" in text:
            return "video_content"

        if "commit" in text:
            return "code_event"

        if "github" in text:
            return "github_event"

        if "note" in text:
            return "obsidian_note"

        return "generic_event"

    # =====================================================
    # SCORING
    # =====================================================
    def _score(self, source, data):

        base = {
            "github": 0.9,
            "instagram": 0.7,
            "youtube": 0.6,
            "claude": 1.0,
            "obsidian": 0.8
        }

        score = base.get(source, 0.5)

        text = str(data).lower()

        if "ai" in text:
            score += 0.1

        if "automation" in text:
            score += 0.1

        if "tutorial" in text:
            score += 0.1

        if "error" in text:
            score -= 0.2

        return max(0.0, min(score, 1.0))

    # =====================================================
    # TAGGING
    # =====================================================
    def _tag(self, data):

        text = str(data).lower()

        tags = []

        if "ai" in text:
            tags.append("ai")

        if "python" in text:
            tags.append("coding")

        if "automation" in text:
            tags.append("automation")

        if "instagram" in text:
            tags.append("social")

        if "github" in text:
            tags.append("dev")

        if "saved" in text:
            tags.append("saved")

        return tags

    # =====================================================
    # MEMORY STORE
    # =====================================================
    def _store(self, event):

        if self.graph:
            self.graph.add_node("memory_event", event)