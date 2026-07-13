from datetime import datetime
import traceback


try:
    from core.events.event_bus import EventBus
except Exception:
    EventBus = None



class Orchestrator:

    """
    =====================================================
    JARVIS OS - ORCHESTRATOR V4
    =====================================================

    Central intelligence layer.

    Responsible for:

    - Brain decisions
    - Planning
    - Execution
    - Safety
    - Memory
    - Events
    - Connectors
    - UI state
    - Voice integration

    =====================================================
    """



    def __init__(
        self,
        registry,
        memory=None,
        logger=None,
        self_improver=None,
        experiment_engine=None,
        sandbox=None,
        brain=None,
        event_bus=None
    ):


        # CORE

        self.registry = registry
        self.memory = memory
        self.logger = logger
        self.self_improver = self_improver



        # EVENTS

        if event_bus:

            self.event_bus = event_bus

        elif EventBus:

            self.event_bus = EventBus()

        else:

            self.event_bus = None



        # INTELLIGENCE

        self.experiment = experiment_engine
        self.sandbox = sandbox



        # BRAIN

        self.brain = (
            brain
            or
            self._init_brain()
        )



        # LIVE STATE

        self.state = {

            "status": "idle",

            "current_request": None,

            "current_step": None,

            "last_result": None,

            "history": []

        }



        # SUBSYSTEMS

        self.planner = None

        self.safe = None

        self.graph = None



        self._init_subsystems()



        print(
            "🧠 ORCHESTRATOR V4 ONLINE"
        )



    # =====================================================
    # EVENTS
    # =====================================================


    def emit(
        self,
        event,
        data=None
    ):


        try:

            if self.event_bus:

                self.event_bus.publish(
                    event,
                    data
                )

        except Exception:

            pass



    # =====================================================
    # SAFE DEFAULT BRAIN
    # =====================================================


    def _init_brain(self):


        class DummyBrain:


            def decide(
                self,
                data
            ):


                return {

                    "plan":
                    "retrieve_context",

                    "confidence":
                    0.5

                }


        return DummyBrain()
            # =====================================================
    # SUBSYSTEM INITIALIZATION
    # =====================================================


    def _init_subsystems(self):

        try:

            from core.planner_engine import PlannerEngine

            from core.safe_execution_controller import (
                SafeExecutionController
            )

            from core.memory_graph_engine import (
                MemoryGraphEngine
            )


            self.planner = PlannerEngine()

            self.safe = SafeExecutionController()

            self.graph = MemoryGraphEngine()


            print(
                "✅ Core subsystems loaded"
            )


        except Exception as e:

            print(
                "⚠️ Subsystem loading error:",
                e
            )



    # =====================================================
    # STATUS API
    # =====================================================


    def get_status(self):


        return {

            "status":
                self.state["status"],


            "request":
                self.state["current_request"],


            "step":
                self.state["current_step"],


            "history":

                len(
                    self.state["history"]
                )

        }





    # =====================================================
    # MAIN EXECUTION ENGINE
    # =====================================================


    def execute(
        self,
        brain_output: dict
    ):


        request = (

            brain_output.get(
                "request"
            )

            or

            brain_output.get(
                "task",
                "unknown"
            )

        )


        decision = brain_output.get(
            "decision"
        )



        self.state["status"] = "thinking"

        self.state["current_request"] = request



        self.emit(
            "thinking_started",
            {
                "request": request
            }
        )



        print(
            f"\n🤖 ORCHESTRATOR V4 → {request}"
        )



        # =================================================
        # MEMORY GRAPH INPUT
        # =================================================


        input_id = None


        if self.graph:

            try:

                input_id = self.graph.add_node(
                    "input",
                    brain_output
                )


            except Exception:

                pass




        # =================================================
        # PLAN GENERATION
        # =================================================


        try:


            self.emit(
                "planning_started"
            )



            if self.experiment:


                plans = self.experiment.generate_plans(

                    request,

                    brain_output

                )


                _, plan = self.experiment.evaluate_plans(

                    plans,

                    brain_output

                )


            elif self.planner:


                plan = self.planner.build_plan(

                    request,

                    brain_output

                )


            else:


                plan = []




            self.emit(

                "plan_created",

                {
                    "plan": plan
                }

            )



        except Exception as e:


            return {

                "status":
                    "failed",

                "error":
                    f"planning_error {e}"

            }





        # =================================================
        # SANDBOX CHECK
        # =================================================


        if self.sandbox:


            try:


                simulation = self.sandbox.simulate(

                    plan,

                    brain_output

                )



                if simulation.get(
                    "decision"
                ) == "BLOCK":


                    self.state["status"] = "blocked"



                    self.emit(

                        "task_blocked",

                        simulation

                    )


                    return {

                        "status":
                            "blocked",

                        "simulation":
                            simulation

                    }



                plan = simulation.get(

                    "modified_plan",

                    plan

                )



            except Exception as e:


                print(
                    "Sandbox error:",
                    e
                )






        # =================================================
        # EXECUTION LOOP
        # =================================================


        results = []



        for step in plan:


            self.state["current_step"] = step



            self.emit(

                "step_started",

                {
                    "step": step
                }

            )



            print(
                f"\n⚙️ Step → {step}"
            )



            try:



                # -----------------------------
                # SAFETY
                # -----------------------------


                if self.safe:


                    validation = self.safe.validate({

                        "request":
                            request,


                        "decision":
                            decision,


                        "action":
                            step

                    })



                    if not validation.get(
                        "approved",
                        True
                    ):


                        blocked = {

                            "step":
                                step,

                            "status":
                                "blocked",

                            "risk":
                                validation.get(
                                    "risk"
                                )

                        }



                        results.append(
                            blocked
                        )


                        self.emit(

                            "step_blocked",

                            blocked

                        )


                        continue





                # -----------------------------
                # EXECUTION
                # -----------------------------


                result = self._execute_step(

                    step,

                    decision

                )



                results.append({

                    "step":
                        step,


                    "result":
                        result

                })



                if result.get(
                    "status"
                ) == "success":


                    self.emit(

                        "step_completed",

                        result

                    )



                else:


                    self.emit(

                        "step_failed",

                        result

                    )



                    break



            except Exception as e:


                error = {

                    "step":
                        step,


                    "status":
                        "failed",


                    "error":
                        str(e),


                    "trace":
                        traceback.format_exc()

                }


                results.append(
                    error
                )


                self.emit(

                    "step_failed",

                    error

                )



        # =================================================
        # FINAL RESULT
        # =================================================


        final = {


            "status":
                "completed",


            "request":
                request,


            "decision":
                decision,


            "plan":
                plan,


            "results":
                results,


            "timestamp":
                datetime.now().isoformat()

        }



        self.state["status"] = "completed"

        self.state["last_result"] = final



        self.state["history"].append(
            final
        )



        self.emit(

            "task_completed",

            final

        )



        self._log(

            brain_output,

            final

        )



        return final
            # =====================================================
    # CONNECTOR EXECUTION ENGINE
    # =====================================================


    def _execute_step(
        self,
        step,
        decision
    ):


        try:


            connector = None



            # ---------------------------------------------
            # FIND CONNECTOR
            # ---------------------------------------------


            if decision:


                connector = self.registry.get(
                    decision
                )



            # fallback

            if not connector:


                connectors = getattr(

                    self.registry,

                    "connectors",

                    {}

                )


                if connectors:


                    connector = list(

                        connectors.values()

                    )[0]




            if not connector:


                return {

                    "status":
                        "failed",

                    "error":
                        "connector_not_found"

                }




            # ---------------------------------------------
            # CONNECT
            # ---------------------------------------------


            if not getattr(

                connector,

                "connected",

                False

            ):


                connector.connect()





            # ---------------------------------------------
            # REAL ACTION
            # ---------------------------------------------


            if hasattr(

                connector,

                step

            ):


                action = getattr(

                    connector,

                    step

                )


                output = action()



                return {


                    "status":
                        "success",


                    "connector":
                        getattr(

                            connector,

                            "name",

                            "unknown"

                        ),


                    "action":
                        step,


                    "output":
                        output

                }





            # ---------------------------------------------
            # SIMULATION MODE
            # ---------------------------------------------


            return {


                "status":
                    "success",


                "connector":
                    getattr(

                        connector,

                        "name",

                        "unknown"

                    ),


                "action":
                    step,


                "output":
                    f"executed_{step}"

            }




        except Exception as e:



            return {


                "status":
                    "failed",


                "error":
                    str(e),


                "trace":
                    traceback.format_exc()

            }





    # =====================================================
    # MEMORY + LOGGING
    # =====================================================


    def _log(
        self,
        brain_output,
        result
    ):


        entry = {


            "timestamp":
                datetime.now().isoformat(),


            "input":
                brain_output,


            "output":
                result

        }



        if self.memory:


            try:


                self.memory.save_event({

                    "type":

                        "orchestrator_v4",


                    "data":

                        entry

                })


            except Exception:


                pass





        if self.logger:


            try:


                self.logger(
                    entry
                )


            except Exception:


                pass





    # =====================================================
    # VOICE COMMAND API
    # =====================================================


    def command(
        self,
        request,
        decision=None
    ):


        """
        Entry point for:

        - microphone
        - UI
        - mobile app
        - dashboard


        Example:

        Jarvis,
        analyse ce reel Instagram

        """


        return self.execute({

            "request":
                request,


            "decision":
                decision

        })







    # =====================================================
    # NATURAL LANGUAGE ROUTER
    # =====================================================


    def process_command(
        self,
        text
    ):


        text = text.lower()



        # Instagram


        if (

            "instagram" in text

            or

            "reel" in text

        ):


            return self.command(

                text,

                "instagram"

            )





        # GitHub / code


        if (

            "code" in text

            or

            "programme" in text

        ):


            return self.command(

                text,

                "github"

            )





        # Default brain


        return self.command(

            text,

            None

        )







    # =====================================================
    # JARVIS REPORT
    # =====================================================


    def generate_report(self):


        return {


            "system":

                "ONLINE",


            "status":

                self.state["status"],


            "current_request":

                self.state["current_request"],


            "current_step":

                self.state["current_step"],


            "tasks_completed":

                len(

                    self.state["history"]

                ),


            "last_update":

                datetime.now().isoformat()

        }






    # =====================================================
    # HISTORY
    # =====================================================


    def get_history(
        self,
        limit=10
    ):


        return self.state["history"][-limit:]






    # =====================================================
    # VOICE RESPONSE
    # =====================================================


    def generate_response(
        self,
        result
    ):


        if result.get(
            "status"
        ) == "completed":


            return (

                "Commande terminée. "

                +

                str(

                    len(

                        result.get(

                            "results",

                            []

                        )

                    )

                )

                +

                " étapes exécutées."

            )




        if result.get(
            "status"
        ) == "failed":


            return (

                "Une erreur est survenue. "

                +

                result.get(

                    "error",

                    "erreur inconnue"

                )

            )



        return "Commande en cours."