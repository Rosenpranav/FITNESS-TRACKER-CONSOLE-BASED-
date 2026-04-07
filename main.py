from repositories.user_repository import UserRepository
from repositories.activity_repository import ActivityRepository
from repositories.workout_plan_repository import WorkoutPlanRepository
from repositories.goal_repository import GoalRepository
from repositories.social_repository import SocialRepository

from services.user_service import UserService
from services.activity_service import ActivityService
from services.workout_plan_service import WorkoutPlanService
from services.goal_service import GoalService
from services.social_service import SocialService

from controllers.user_controller import UserController
from controllers.activity_controller import ActivityController
from controllers.workout_plan_controller import WorkoutPlanController
from controllers.goal_controller import GoalController
from controllers.social_controller import SocialController

from views.user_view import UserView
from views.activity_view import ActivityView
from views.workout_plan_view import WorkoutPlanView
from views.goal_view import GoalView
from views.social_view import SocialView

user_repo = UserRepository()
activity_repo = ActivityRepository()
plan_repo = WorkoutPlanRepository()
goal_repo = GoalRepository()
social_repo = SocialRepository()

user_service = UserService(user_repo)
activity_service = ActivityService(activity_repo, user_repo)
plan_service = WorkoutPlanService(plan_repo)
goal_service = GoalService(goal_repo, user_repo)
social_service = SocialService(social_repo)

user_ctrl = UserController(user_service)
activity_ctrl = ActivityController(activity_service)
plan_ctrl = WorkoutPlanController(plan_service)
goal_ctrl = GoalController(goal_service)
social_ctrl = SocialController(social_service)

user1 = user_ctrl.create_user(1, 'Alice', 28, 'alice@example.com')
UserView.display_user(user1)

activity1 = activity_ctrl.log_activity(1, 101, 'Running', 30, 250)
ActivityView.display_activity(activity1)

plan1 = plan_ctrl.create_plan(1, 'Morning Routine', ['Running', 'Push-ups'])
WorkoutPlanView.display_plan(plan1)

goal1 = goal_ctrl.set_goal(1, 201, 'Lose Weight', 5)
GoalView.display_goal(goal1)

conn1 = social_ctrl.add_friend(1, 2)
SocialView.display_connection(conn1)
